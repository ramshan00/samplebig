from motor.motor_asyncio import AsyncIOMotorClient
from app.core import settings

client = AsyncIOMotorClient(settings.MONGO_URI)
db = client["job_agent"]
