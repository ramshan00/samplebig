# backend/app/routes/proposal.py
import os, json
from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse
from app.core import settings

router = APIRouter()
# If you have google generative ai installed and a key, we will use it.
# If not configured we fallback to a template.

# Attempt to import google.generativeai (graceful)
try:
    import google.generativeai as genai
    _HAS_GENAI = True
except Exception:
    genai = None
    _HAS_GENAI = False

if _HAS_GENAI and settings.GEMINI_API_KEY:
    genai.configure(api_key=settings.GEMINI_API_KEY)

def call_gemini_sync(prompt: str) -> str:
    """
    Call Gemini/GenAI synchronously and return text.
    This function tries a few common method names to be resilient to minor SDK differences.
    """
    if not _HAS_GENAI or not settings.GEMINI_API_KEY:
        return ""
    # Try common methods (adaptable)
    try:
        # modern genai top-level generate_text style
        resp = genai.generate(prompt=prompt, model="gemini-1.5-flash")
        # response shape may vary — try to extract text safely
        if hasattr(resp, "text") and resp.text:
            return resp.text
        if isinstance(resp, dict):
            # some SDKs return dict
            return resp.get("candidates", [{}])[0].get("content", "")
        return str(resp)
    except Exception:
        try:
            # older SDK shapes
            model = genai.GenerativeModel("gemini-1.5-flash")
            resp = model.generate_content(prompt)
            # attempt to extract
            text = getattr(resp, "text", None)
            if text:
                return text
            return str(resp)
        except Exception:
            return ""

@router.post("/generate")
async def generate_proposal(payload: dict):
    resume_text = payload.get("resume_text", "")
    job = payload.get("job")
    if not resume_text or not job:
        raise HTTPException(status_code=400, detail="resume_text and job required")

    prompt = (
        f"You are a helpful assistant. Produce a concise cover letter (max 300 words) "
        f"tailored to the job below.\n\nJOB:\n{job.get('title')} at {job.get('company')}\n{job.get('description')}\n\n"
        f"RESUME (short):\n{resume_text[:2000]}\n\nReturn a polished cover letter."
    )

    # Try Gemini (sync) — if not available, use fallback template
    text_out = call_gemini_sync(prompt)
    if not text_out:
        # fallback simple generator
        text_out = (
            f"Dear {job.get('company')},\n\n"
            f"I am writing to express my interest in the {job.get('title')} role. "
            f"With experience in {', '.join(payload.get('skills',[])) or 'relevant technologies'}, "
            "I am confident I can contribute to your team.\n\n"
            "Sincerely,\nCandidate"
        )

    # Stream the result in small chunks to simulate token streaming
    chunk_size = 80
    async def streamer():
        for i in range(0, len(text_out), chunk_size):
            yield text_out[i:i+chunk_size]
    return StreamingResponse(streamer(), media_type="text/plain; charset=utf-8")
