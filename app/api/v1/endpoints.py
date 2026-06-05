from fastapi import APIRouter, BackgroundTasks, HTTPException
from app.core.queue import global_queue
from pydantic import BaseModel

router = APIRouter()

class TaskRequest(BaseModel):
    type: str
    payload: dict

@router.post("/tasks")
async def create_task(request: TaskRequest):
    task_id = await global_queue.enqueue(request.type, request.payload)
    return {"task_id": task_id, "status": "queued"}

@router.get("/tasks/{task_id}")
async def get_task_status(task_id: str):
    status = global_queue.get_status(task_id)
    if status["status"] == "not_found":
        raise HTTPException(status_code=404, detail="Task not found")
    return status
