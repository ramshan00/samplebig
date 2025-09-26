from fastapi import APIRouter
from app.db import mongo
import uuid, datetime

router = APIRouter()

@router.post("/create")
async def create_task(payload: dict):
    tid = str(uuid.uuid4())
    doc = {
        "task_id": tid,
        "payload": payload,
        "status": "queued",
        "logs": [],
        "created_at": datetime.datetime.utcnow()
    }
    await mongo.db.tasks.insert_one(doc)
    return {"task_id": tid}

@router.get("/{tid}")
async def task_status(tid: str):
    doc = await mongo.db.tasks.find_one({"task_id": tid})
    if not doc:
        return {"status": "not_found"}
    doc["_id"] = str(doc["_id"])
    return doc
