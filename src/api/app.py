from __future__ import annotations
from contextlib import asynccontextmanager
from typing import List, Optional, Dict
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from loguru import logger
from pydantic import BaseModel, Field
import hashlib
import time

from src.config import get_settings
from src.retrieval.generator import generate_response, NOT_FOUND_MESSAGE
from src.retrieval.retriever import retrieve_async, RetrievedQA


# Simple in-memory cache
_cache: Dict[str, dict] = {}
CACHE_TTL = 3600  # 1 hour

# Simple in-memory session memory
_sessions: Dict[str, List[dict]] = {}


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting Python Q&A RAG API...")
    settings = get_settings()
    logger.info(f"ChromaDB collection: {settings.chroma_collection_name}")
    yield
    logger.info("Shutting down API.")


app = FastAPI(
    title="Python Programming Q&A Assistant",
    description="An AI-powered RAG system that answers Python programming questions grounded in Stack Overflow Q&A data.",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class AskRequest(BaseModel):
    question: str = Field(..., min_length=3, max_length=1000)
    session_id: Optional[str] = Field(None, description="Optional session ID for conversation memory")
    top_k: Optional[int] = Field(None, ge=1, le=20)


class SourceReference(BaseModel):
    question_id: str
    title: str
    score: float


class AskResponse(BaseModel):
    question: str
    answer: str
    found: bool
    confidence: str
    chunks_used: int
    sources: List[SourceReference]
    cached: bool = False


class HealthResponse(BaseModel):
    status: str
    embedding_provider: str
    mongodb_db: str


@app.get("/health", response_model=HealthResponse, tags=["System"])
async def health_check():
    settings = get_settings()
    return HealthResponse(
        status="ok",
        embedding_provider=settings.embedding_provider,
        mongodb_db=settings.mongodb_db_name,
    )


def _cache_key(question: str) -> str:
    return hashlib.md5(question.lower().strip().encode()).hexdigest()


def _rewrite_query_with_history(question: str, session_id: Optional[str]) -> str:
    """If session has history, prepend last question for context in vague follow-ups."""
    if not session_id or session_id not in _sessions:
        return question

    history = _sessions[session_id]
    if not history:
        return question

    # Simple heuristic: if question is short/vague, prepend last question's topic
    vague_indicators = ["it", "that", "this", "how", "why", "what about"]
    first_word = question.lower().split()[0] if question.split() else ""

    if len(question.split()) <= 6 and first_word in vague_indicators:
        last_q = history[-1]["question"]
        return f"{last_q} {question}"

    return question


@app.post("/ask", response_model=AskResponse, tags=["Q&A"])
async def ask(request: AskRequest):
    """
    Ask a Python programming question.

    Returns a grounded answer based on Stack Overflow Q&A data, with source
    citations and a confidence score based on retrieval similarity.
    """
    logger.info(f"Question received: {request.question!r}")

    # Check cache
    cache_key = _cache_key(request.question)
    if cache_key in _cache:
        cached_entry = _cache[cache_key]
        if time.time() - cached_entry["timestamp"] < CACHE_TTL:
            logger.info("Returning cached response")
            response = AskResponse(**cached_entry["response"])
            response.cached = True
            return response

    # Query rewriting for follow-up questions
    effective_query = _rewrite_query_with_history(request.question, request.session_id)
    if effective_query != request.question:
        logger.info(f"Rewritten query: {effective_query!r}")

    try:
        chunks: List[RetrievedQA] = await retrieve_async(
            query=effective_query,
            top_k=request.top_k,
        )
    except Exception as e:
        logger.error(f"Retrieval error: {e}")
        raise HTTPException(status_code=503, detail=f"Retrieval failed: {e}")

    result = generate_response(query=effective_query, chunks=chunks)

    response = AskResponse(
        question=request.question,
        answer=result.answer,
        found=result.found,
        confidence=result.confidence,
        chunks_used=result.chunks_used,
        sources=[SourceReference(**s) for s in result.sources],
        cached=False,
    )

    # Update cache
    _cache[cache_key] = {"response": response.model_dump(), "timestamp": time.time()}

    # Update session history
    if request.session_id:
        if request.session_id not in _sessions:
            _sessions[request.session_id] = []
        _sessions[request.session_id].append({
            "question": request.question,
            "answer": result.answer,
        })
        # Keep only last 5 exchanges
        _sessions[request.session_id] = _sessions[request.session_id][-5:]

    return response


@app.get("/session/{session_id}", tags=["Session"])
async def get_session(session_id: str):
    """Get conversation history for a session."""
    return {"session_id": session_id, "history": _sessions.get(session_id, [])}