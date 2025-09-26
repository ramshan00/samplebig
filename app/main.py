# backend/app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import jobs, resume, match, proposal, summarize, tasks

app = FastAPI(title="Job Agent Backend (native streaming)")

# allow frontend local dev
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(jobs.router, prefix="/jobs", tags=["jobs"])
app.include_router(resume.router, prefix="/resume", tags=["resume"])
app.include_router(match.router, prefix="/match", tags=["match"])
app.include_router(proposal.router, prefix="/proposal", tags=["proposal"])
app.include_router(summarize.router, prefix="/summarize", tags=["summarize"])
app.include_router(tasks.router, prefix="/tasks", tags=["tasks"])

@app.get("/")
async def root():
    return {"message": "Job Agent Backend running"}
