from fastapi import FastAPI
from routes.task_routes import router as task_router

app = FastAPI(title="AI Personal Life Manager Backend")

@app.get("/")
def home():
    return {"message": "Backend Running"}

app.include_router(task_router, prefix="/tasks")
