from fastapi import FastAPI, BackgroundTasks, HTTPException
from pydantic import BaseModel
from database import init_db, create_task, update_task_status, get_task
from gemini_client import GeminiClient
import uvicorn
import os

app = FastAPI(title="Async Research Assistant API")

# Initialize DB on startup
@app.on_event("startup")
def on_startup():
    init_db()

class ResearchRequest(BaseModel):
    query: str

def perform_research_task(task_id: str, query: str):
    """Background task to run the research"""
    try:
        update_task_status(task_id, "processing")
        
        client = GeminiClient()
        result = client.search_and_summarize(query)
        
        update_task_status(task_id, "completed", result)
    except Exception as e:
        print(f"Task {task_id} failed: {e}")
        update_task_status(task_id, "failed", str(e))

@app.post("/research")
async def start_research(request: ResearchRequest, background_tasks: BackgroundTasks):
    """Start a new research task"""
    task_id = create_task(request.query)
    background_tasks.add_task(perform_research_task, task_id, request.query)
    return {"task_id": task_id, "status": "pending"}

@app.get("/tasks/{task_id}")
async def get_research_status(task_id: str):
    """Get the status and result of a research task"""
    task = get_task(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@app.get("/")
def read_root():
    return {"message": "Research Assistant API is running"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8001, reload=True)
