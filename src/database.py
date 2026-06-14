from __future__ import annotations
from functools import lru_cache
from loguru import logger
import chromadb
from src.config import get_settings


@lru_cache
def get_chroma_client():
    settings = get_settings()
    client = chromadb.PersistentClient(path=settings.chroma_persist_dir)
    logger.info(f"ChromaDB client initialised at {settings.chroma_persist_dir}")
    return client


def get_qa_collection():
    settings = get_settings()
    client = get_chroma_client()
    collection = client.get_or_create_collection(
        name=settings.chroma_collection_name,
        metadata={"hnsw:space": "cosine"},
    )
    return collection