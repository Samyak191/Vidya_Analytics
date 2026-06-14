# 🐍 Python Programming Q&A Assistant

An AI-powered RAG (Retrieval-Augmented Generation) system that answers Python programming questions grounded in Stack Overflow Q&A data.

**Live Demo:** https://vidya-analytics.onrender.com/docs

---

## Architecture Overview

User Question

│

▼

FastAPI REST API (POST /ask)

│

▼

Query Embedding (fastembed — bge-small-en-v1.5, local, no API)

│

▼

ChromaDB Vector Search (cosine similarity, top-5 chunks)

│

▼

RAG Generator (Groq — Llama 3.3 70B)

│

▼

Structured Response (answer + confidence + sources + cached flag)

---

## Features

- **RAG Pipeline** — Retrieves relevant Stack Overflow answers before generating a response
- **Source Citations** — Every answer includes the Stack Overflow questions it was grounded in
- **Confidence Scoring** — Returns `high`, `medium`, or `low` based on retrieval similarity scores
- **Response Caching** — Repeated questions return instantly from in-memory cache (1-hour TTL)
- **Session Memory** — Supports multi-turn conversations via `session_id`; vague follow-up questions are automatically rewritten using conversation history
- **Out-of-scope Detection** — Transparently flags when a question falls outside the Python dataset

---

## Dataset

Stack Overflow Python Questions & Answers from Kaggle:
- Original dataset: 607,282 questions, 987,122 answers
- Filtered to: Top 3,000 Q&A pairs by question score (≥5) with best answer (score ≥2)
- HTML cleaned, chunked at 600 tokens
- Embedded using fastembed (bge-small-en-v1.5, 384 dimensions)

---

## Tech Stack

| Component | Technology | Why |
|---|---|---|
| API Framework | FastAPI | Async, fast, auto-docs |
| Vector Database | ChromaDB | Local, no infra needed, perfect for this scale |
| Embeddings | fastembed (bge-small-en-v1.5) | Local, no API limits, lightweight (no torch) |
| LLM Generation | Groq (Llama 3.3 70B) | Fast inference, free tier, instruction-following |
| Deployment | Render.com | Free tier, auto-deploy from GitHub |

---

## Project Structure

python-qa-rag/

├── main.py                        # Entry point

├── requirements.txt

├── Procfile                       # Render deployment

├── TEST_RESULTS.md                # 8 test queries with observations

├── src/

│   ├── config.py                  # Settings

│   ├── database.py                # ChromaDB helpers

│   ├── embeddings.py              # fastembed local embedder

│   ├── chunking.py                # Q&A pair chunker

│   ├── ingestion/

│   │   ├── prepare_data.py        # Dataset preparation from CSV

│   │   └── ingest.py              # Embedding + ChromaDB ingestion

│   ├── retrieval/

│   │   ├── retriever.py           # Vector search

│   │   └── generator.py          # Groq RAG generation

│   └── api/

│       └── app.py                 # FastAPI routes

└── chroma_db/                     # Persisted vector store (3000 Q&A pairs)

---

## Setup Instructions

### Prerequisites
- Python 3.10+
- Groq API key (free at [console.groq.com](https://console.groq.com))

### 1. Clone the repository
```bash
git clone https://github.com/Samyak191/python-qa-rag.git
cd python-qa-rag
```

### 2. Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment
Create a `.env` file:
GROQ_API_KEY=your_groq_api_key_here

GROQ_CHAT_MODEL=llama-3.3-70b-versatile

CHROMA_PERSIST_DIR=./chroma_db

CHROMA_COLLECTION_NAME=python_qa

EMBEDDING_MODEL_NAME=bge-small-en-v1.5

CHUNK_SIZE=600

VECTOR_SEARCH_TOP_K=5

SIMILARITY_THRESHOLD=0.3

API_HOST=0.0.0.0

API_PORT=8000

### 5. Run the API
```bash
python main.py
```

API available at `http://localhost:8000`
Interactive docs at `http://localhost:8000/docs`

---

## API Documentation

### POST /ask
```json
{
  "question": "What does the yield keyword do in Python?",
  "session_id": "optional-session-id",
  "top_k": 5
}
```

**Response:**
```json
{
  "question": "What does the yield keyword do in Python?",
  "answer": "The yield keyword is used to define generators...",
  "found": true,
  "confidence": "high",
  "chunks_used": 5,
  "sources": [
    {"question_id": "231767", "title": "What does the 'yield' keyword do?", "score": 0.948}
  ],
  "cached": false
}
```

### GET /health
Returns service status.

### GET /session/{session_id}
Returns conversation history for a session.

---

## Dataset Preparation (Optional — data already included)

If you want to rebuild the dataset from scratch:

1. Download from [Kaggle](https://www.kaggle.com/datasets/stackoverflow/pythonquestions)
2. Place `Questions.csv`, `Answers.csv`, `Tags.csv` in root folder
3. Run preparation:
```bash
python -m src.ingestion.prepare_data
```
4. Run ingestion:
```bash
python -m src.ingestion.ingest
```

---

## Scaling for 100+ Concurrent Users

| Challenge | Solution |
|---|---|
| Embedding bottleneck | fastembed is CPU-based and thread-safe; run multiple workers |
| LLM latency | Groq already provides ~200ms inference; add async queuing for bursts |
| Vector search | ChromaDB handles concurrent reads well; migrate to Pinecone/Weaviate for massive scale |
| Caching | Upgrade in-memory cache to Redis for persistence across workers |
| API | Use `uvicorn --workers 4` or deploy behind a load balancer |
| Cost | Cache hit rate reduces Groq API calls; local embeddings = zero embedding cost |

