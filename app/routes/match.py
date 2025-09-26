from fastapi import APIRouter, HTTPException
from app.services.embedding import find_similar_jobs_from_text
from app.db import mongo

router = APIRouter()

@router.post("/", summary="Match resume text to jobs using embeddings + skill overlap")
async def match_resume(payload: dict):
    # payload: { "resume_text": "...", "top_k": 5 }
    text = payload.get("resume_text") or ""
    top_k = int(payload.get("top_k", 7))
    if not text:
        raise HTTPException(400, "resume_text required")
    # find by embeddings
    sim = find_similar_jobs_from_text(text, top_k=top_k)
    # fetch job docs from mongo for metadata
    results = []
    for item in sim:
        job_id = item.get("job_id")
        job_doc = await mongo.db.jobs.find_one({"_id": job_id})
        if job_doc:
            job_doc["score"] = item.get("score")
            results.append(job_doc)
    return {"matches": results}
