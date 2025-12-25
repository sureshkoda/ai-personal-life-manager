from fastapi import APIRouter

router = APIRouter()

tasks = []

@router.post("/")
def add_task(task: dict):
    tasks.append(task)
    return {"message": "Task added", "task": task}

@router.get("/")
def get_tasks():
    return tasks
