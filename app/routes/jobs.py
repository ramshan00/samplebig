# backend/app/routes/jobs.py
from fastapi import APIRouter
import json, os

router = APIRouter()

JOBS_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "jobs.json"))

@router.get("/list")
async def list_jobs(skip: int = 0, limit: int = 50):
    with open(JOBS_PATH, "r", encoding="utf-8") as f:
        jobs = json.load(f)
    return {"count": len(jobs), "jobs": jobs[skip:skip+limit]}

@router.get("/{job_id}")
async def get_job(job_id: int):
    with open(JOBS_PATH, "r", encoding="utf-8") as f:
        jobs = json.load(f)
    job = next((j for j in jobs if j["id"] == job_id), None)
    return {"job": job}
