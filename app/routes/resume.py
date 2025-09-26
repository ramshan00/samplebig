# backend/app/routes/resume.py
from fastapi import APIRouter, Body, HTTPException
from app.services.skill_extraction import extract_skills

router = APIRouter()

@router.post("/parse")
async def parse_resume(payload: dict = Body(...)):
    text = payload.get("text","")
    if not text:
        raise HTTPException(status_code=400, detail="text required")
    skills = extract_skills(text)
    return {"text_snippet": text[:500], "skills": skills}
