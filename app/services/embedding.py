# 
from app.db.chroma_client import upsert_job_vector, query_similar

def index_job(job_id: str, job: dict):
    """
    Create a text blob from job info and upsert its vector into ChromaDB.
    """
    blob = " ".join([
        job.get("title", ""),
        job.get("company", ""),
        job.get("description", "")[:3000],
        " ".join(job.get("skills", []))
    ])
    return upsert_job_vector(job_id, blob)


def find_similar_jobs_from_text(text: str, top_k: int = 5):
    """
    Query ChromaDB for top_k similar jobs given some text.
    """
    res = query_similar(text, top_k=top_k)
    results = []

    # Ensure we have results
    if not res or len(res.get("metadatas", [])) == 0:
        return results

    # Loop through results (Chroma 1.1.0 returns nested lists)
    for i, metadata in enumerate(res["metadatas"][0]):
        doc = res["documents"][0][i] if "documents" in res else None
        dist = res["distances"][0][i] if "distances" in res else None
        results.append({
            "job_id": metadata.get("job_id"),
            "score": 1 - dist if dist is not None else None,
            "snippet": doc
        })

    return results
