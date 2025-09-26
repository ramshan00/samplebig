# backend/app/routes/summarize.py
from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse
from app.core import settings

router = APIRouter()

# We'll reuse the same safe call pattern as proposal for Gemini sync calls
try:
    import google.generativeai as genai
    _HAS_GENAI = True
except Exception:
    genai = None
    _HAS_GENAI = False

if _HAS_GENAI and settings.GEMINI_API_KEY:
    genai.configure(api_key=settings.GEMINI_API_KEY)

def call_gemini_sync_for_summary(text: str) -> str:
    if not _HAS_GENAI or not settings.GEMINI_API_KEY:
        return ""
    try:
        resp = genai.generate(prompt=f"Summarize in 3 bullets:\n\n{text[:3000]}", model="gemini-1.5-flash")
        if hasattr(resp, "text"):
            return resp.text
        if isinstance(resp, dict):
            return resp.get("candidates", [{}])[0].get("content", "")
        return str(resp)
    except Exception:
        return ""

@router.post("/text")
async def summarize_text(payload: dict):
    text = payload.get("text","")
    if not text:
        raise HTTPException(status_code=400, detail="text required")
    out = call_gemini_sync_for_summary(text)
    if not out:
        # naive fallback: top 3 sentences
        parts = text.replace("\n"," ").split(". ")
        bullets = parts[:3]
        out = "\n".join([f"- {b.strip()}." for b in bullets if b.strip()]) or text[:300]
    chunk_size = 120
    async def gen():
        for i in range(0, len(out), chunk_size):
            yield out[i:i+chunk_size]
    return StreamingResponse(gen(), media_type="text/plain; charset=utf-8")
