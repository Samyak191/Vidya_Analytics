from __future__ import annotations
from typing import List
from loguru import logger


class FastEmbedder:
    def __init__(self) -> None:
        from fastembed import TextEmbedding
        logger.info("Loading fastembed model: bge-small-en-v1.5")
        self._model = TextEmbedding()
        logger.info("Fastembed model ready.")

    def embed_texts(self, texts: List[str]) -> List[List[float]]:
        embeddings = list(self._model.embed(texts))
        return [e.tolist() for e in embeddings]

    def embed_text(self, text: str) -> List[float]:
        return self.embed_texts([text])[0]


_embedder_instance: FastEmbedder | None = None


def get_embedder() -> FastEmbedder:
    global _embedder_instance
    if _embedder_instance is None:
        _embedder_instance = FastEmbedder()
    return _embedder_instance