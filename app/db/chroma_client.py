import chromadb
from chromadb.config import Settings
from sentence_transformers import SentenceTransformer
from app.core import settings
import os

# Ensure the directory exists
os.makedirs(settings.CHROMA_DIR, exist_ok=True)

# === Chroma client (1.1.0) with persistence ===
chroma_settings = Settings(
    chroma_db_impl="duckdb+parquet",
    persist_directory=settings.CHROMA_DIR
)

chroma_client = chromadb.Client(settings=chroma_settings)

# Create or get 'jobs' collection
jobs_collection = chroma_client.get_or_create_collection(
    name="jobs",
    metadata={"hnsw:space": "cosine"}
)

# === Sentence-Transformers model for embeddings ===
embed_model = SentenceTransformer("all-MiniLM-L6-v2")

def embed_text(text: str):
    return embed_model.encode([text])[0].tolist()

def upsert_job_vector(job_id: str, text_blob: str):
    emb = embed_text(text_blob)
    jobs_collection.upsert([{
        "id": job_id,
        "metadata": {"job_id": job_id},
        "embedding": emb,
        "documents": [text_blob]
    }])
    return job_id

def query_similar(text: str, top_k: int = 5):
    emb = embed_text(text)
    return jobs_collection.query(
        query_embeddings=[emb],
        n_results=top_k,
        include=["metadata", "documents", "distances"]
    )
