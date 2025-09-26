import os
from dotenv import load_dotenv
load_dotenv()

class Settings:
    MONGO_URI = os.getenv("MONGO_URI")
    REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    CHROMA_DIR = os.getenv("CHROMA_DIR", "./.chroma_db")
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    HOST = os.getenv("HOST", "0.0.0.0")
    PORT = int(os.getenv("PORT", 8000))
    JWT_SECRET = os.getenv("JWT_SECRET", "change_me")

settings = Settings()
