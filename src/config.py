from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # ChromaDB
    chroma_persist_dir: str = "./chroma_db"
    chroma_collection_name: str = "python_qa"

    # Local embeddings
    embedding_model_name: str = "all-MiniLM-L6-v2"

    # Groq
    groq_api_key: str = ""
    groq_chat_model: str = "llama-3.3-70b-versatile"

    # Chunking / Retrieval
    chunk_size: int = 600
    vector_search_top_k: int = 5
    similarity_threshold: float = 0.3  # cosine distance based, lower threshold for MiniLM

    # API
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    api_reload: bool = True


@lru_cache
def get_settings() -> Settings:
    return Settings()