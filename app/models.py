from pydantic import BaseModel, EmailStr
from typing import List, Optional

class JobIn(BaseModel):
    title: str
    company: str
    description: str
    skills: List[str]
    location: Optional[str] = None
    image: Optional[str] = None

class ResumeIn(BaseModel):
    name: str
    email: EmailStr
    text: str  # full parsed resume text
