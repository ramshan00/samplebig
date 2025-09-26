# backend/app/services/skill_extraction.py
import re
BASE_SKILLS = ["python","fastapi","django","flask","mongodb","sql","spark","airflow","docker","kubernetes","aws","gcp","react","next.js","javascript","typescript","pytorch","tensorflow","nlp","redis"]

def extract_skills(text: str):
    t = (text or "").lower()
    found = []
    for s in BASE_SKILLS:
        if re.search(r'\b' + re.escape(s.lower()) + r'\b', t):
            found.append(s)
    return sorted(list(set(found)))
