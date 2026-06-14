from __future__ import annotations
from dataclasses import dataclass
from typing import List
from loguru import logger
from src.config import get_settings
from src.retrieval.retriever import RetrievedQA


@dataclass
class ChatResponse:
    answer: str
    sources: List[dict]
    chunks_used: int
    found: bool
    confidence: str


NOT_FOUND_MESSAGE = (
    "I could not find a relevant answer in the knowledge base for this question."
)

SYSTEM_PROMPT = """You are a Python Programming Q&A Assistant for data science learners.
Your knowledge source is the Stack Overflow Q&A excerpts provided below.

RULES:
1. Answer primarily based on the provided excerpts.
2. If the excerpts don't contain relevant information, say:
   "I could not find a relevant answer in the knowledge base for this question."
3. You may use your general Python knowledge to clarify or explain concepts better,
   but prioritize and ground your answer in the provided excerpts when relevant.
4. Provide clear, beginner-friendly explanations with code examples where helpful.
5. Keep answers concise and well-structured. Use code blocks for code.
6. If multiple excerpts are relevant, synthesize them into one coherent answer.
"""


def build_context_block(chunks: List[RetrievedQA]) -> str:
    parts = []
    for i, chunk in enumerate(chunks, 1):
        header = f"[Source {i} | Title: {chunk.title} | Relevance: {chunk.score:.2f}]"
        parts.append(f"{header}\n{chunk.text}")
    return "\n\n---\n\n".join(parts)


def _generate_groq(context: str, query: str) -> str:
    from groq import Groq
    import os
    from dotenv import load_dotenv
    load_dotenv()
    settings = get_settings()
    client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
    user_message = (
        f"STACK OVERFLOW EXCERPTS:\n\n{context}\n\n"
        f"─────────────────────────────────\n"
        f"USER QUESTION: {query}"
    )
    response = client.chat.completions.create(
        model=settings.groq_chat_model,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_message},
        ],
        temperature=0.2,
        max_tokens=1200,
    )
    return response.choices[0].message.content.strip()


def _get_confidence(chunks: List[RetrievedQA]) -> str:
    if not chunks:
        return "none"
    avg_score = sum(c.score for c in chunks) / len(chunks)
    if avg_score >= 0.75:
        return "high"
    elif avg_score >= 0.6:
        return "medium"
    return "low"


def generate_response(query: str, chunks: List[RetrievedQA]) -> ChatResponse:
    if not chunks:
        return ChatResponse(
            answer=NOT_FOUND_MESSAGE,
            sources=[],
            chunks_used=0,
            found=False,
            confidence="none",
        )

    context = build_context_block(chunks)

    try:
        answer = _generate_groq(context, query)
    except Exception as e:
        logger.error(f"LLM generation failed: {e}")
        return ChatResponse(answer=NOT_FOUND_MESSAGE, sources=[], chunks_used=0, found=False, confidence="none")

    sources = []
    seen = set()
    for c in chunks:
        if c.question_id not in seen:
            sources.append({
                "question_id": c.question_id,
                "title": c.title,
                "score": round(c.score, 3),
            })
            seen.add(c.question_id)

    return ChatResponse(
        answer=answer,
        sources=sources,
        chunks_used=len(chunks),
        found=True,
        confidence=_get_confidence(chunks),
    )