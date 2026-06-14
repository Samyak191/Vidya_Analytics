from __future__ import annotations
from dataclasses import dataclass
from typing import List, Optional
from loguru import logger
from src.config import get_settings
from src.database import get_qa_collection
from src.embeddings import get_embedder


@dataclass
class RetrievedQA:
    question_id: str
    chunk_index: int
    text: str
    title: str
    score: float
    question_score: int = 0
    answer_score: int = 0


def retrieve_sync(query: str, top_k: Optional[int] = None) -> List[RetrievedQA]:
    settings = get_settings()
    k = top_k or settings.vector_search_top_k

    embedder = get_embedder()
    query_embedding = embedder.embed_text(query)

    collection = get_qa_collection()
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=k,
    )

    chunks = []
    if not results["ids"][0]:
        return chunks

    for i in range(len(results["ids"][0])):
        distance = results["distances"][0][i]
        # ChromaDB cosine distance: 0 = identical, 2 = opposite. Convert to similarity score.
        similarity = 1 - (distance / 2)

        if similarity < settings.similarity_threshold:
            continue

        metadata = results["metadatas"][0][i]
        chunks.append(
            RetrievedQA(
                question_id=metadata["question_id"],
                chunk_index=metadata["chunk_index"],
                text=results["documents"][0][i],
                title=metadata["title"],
                score=similarity,
                question_score=metadata.get("question_score", 0),
                answer_score=metadata.get("answer_score", 0),
            )
        )

    return chunks


async def retrieve_async(query: str, top_k: Optional[int] = None) -> List[RetrievedQA]:
    # ChromaDB client is sync; wrap in async for API compatibility
    return retrieve_sync(query, top_k)