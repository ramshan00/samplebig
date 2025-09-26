import os, time
from redis import Redis
from rq import Queue, Worker, Connection
from app.core import settings
from app.db import mongo
import asyncio

redis_conn = Redis.from_url(settings.REDIS_URL)
q = Queue("default", connection=redis_conn)

# Example task to simulate long-running agent (confirmations)
def long_task_simulation(task_id):
    import pymongo
    client = mongo.client
    db = client["job_agent"]
    db.tasks.update_one({"task_id": task_id}, {"$set": {"status": "running"}})
    for i in range(1,6):
        db.tasks.update_one({"task_id": task_id}, {"$push": {"logs": f"step {i} completed"}})
        time.sleep(2)
    db.tasks.update_one({"task_id": task_id}, {"$set": {"status": "done"}})
    return True

if __name__ == "__main__":
    with Connection(redis_conn):
        worker = Worker(["default"])
        worker.work()
