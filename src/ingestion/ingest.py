"""
Ingest qa_dataset.json into ChromaDB with local embeddings.
"""
from __future__ import annotations
import json
import sys
from pathlib import Path
from loguru import logger
from tqdm import tqdm
from src.chunking import chunk_qa_pair, QAChunk
from src.database import get_qa_collection
from src.embeddings import get_embedder


EMBED_BATCH_SIZE = 100


def main():
    path = Path("qa_dataset.json")
    if not path.exists():
        logger.error("qa_dataset.json not found.")
        sys.exit(1)

    with open(path, encoding="utf-8") as f:
        pairs = json.load(f)

    logger.info(f"Loaded {len(pairs)} Q&A pairs")

    # Build all chunks first
    all_chunks: list[QAChunk] = []
    for pair in pairs:
        chunks = chunk_qa_pair(pair)
        all_chunks.extend(chunks)

    logger.info(f"Total chunks to embed: {len(all_chunks)}")

    embedder = get_embedder()
    collection = get_qa_collection()

    for i in tqdm(range(0, len(all_chunks), EMBED_BATCH_SIZE), desc="Embedding & storing"):
        batch = all_chunks[i:i + EMBED_BATCH_SIZE]
        texts = [c.text for c in batch]
        embeddings = embedder.embed_texts(texts)

        collection.add(
            ids=[c.chroma_id for c in batch],
            embeddings=embeddings,
            documents=texts,
            metadatas=[c.to_metadata() for c in batch],
        )

    logger.success(f"Ingestion complete. {len(pairs)} Q&A pairs → {len(all_chunks)} chunks stored in ChromaDB.")


if __name__ == "__main__":
    main()