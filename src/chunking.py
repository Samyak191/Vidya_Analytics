from __future__ import annotations
from dataclasses import dataclass, field
from typing import List
from src.config import get_settings


@dataclass
class QAChunk:
    question_id: str
    chunk_index: int
    text: str
    title: str
    question_score: int
    answer_score: int
    embedding: List[float] = field(default_factory=list)

    @property
    def chroma_id(self) -> str:
        return f"{self.question_id}_{self.chunk_index}"

    def to_metadata(self) -> dict:
        return {
            "question_id": self.question_id,
            "chunk_index": self.chunk_index,
            "title": self.title,
            "question_score": self.question_score,
            "answer_score": self.answer_score,
        }


def _token_count(text: str) -> int:
    return max(1, int(len(text.split()) / 0.75))


def chunk_qa_pair(pair: dict) -> List[QAChunk]:
    settings = get_settings()
    chunk_size = settings.chunk_size

    full_text = (
        f"Question Title: {pair['title']}\n\n"
        f"Question: {pair['question']}\n\n"
        f"Answer: {pair['answer']}"
    )

    total_tokens = _token_count(full_text)

    if total_tokens <= chunk_size:
        return [
            QAChunk(
                question_id=pair["question_id"],
                chunk_index=0,
                text=full_text,
                title=pair["title"],
                question_score=pair["question_score"],
                answer_score=pair["answer_score"],
            )
        ]

    words = full_text.split()
    chunks = []
    current_words = []
    chunk_idx = 0

    for word in words:
        current_words.append(word)
        if _token_count(" ".join(current_words)) >= chunk_size:
            chunks.append(
                QAChunk(
                    question_id=pair["question_id"],
                    chunk_index=chunk_idx,
                    text=" ".join(current_words),
                    title=pair["title"],
                    question_score=pair["question_score"],
                    answer_score=pair["answer_score"],
                )
            )
            chunk_idx += 1
            current_words = []

    if current_words:
        chunks.append(
            QAChunk(
                question_id=pair["question_id"],
                chunk_index=chunk_idx,
                text=" ".join(current_words),
                title=pair["title"],
                question_score=pair["question_score"],
                answer_score=pair["answer_score"],
            )
        )

    return chunks