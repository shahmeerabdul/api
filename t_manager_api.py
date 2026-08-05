from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class TaskCreate(BaseModel):
    title: str
    category: str

tasks = [
    {"id": 1, "title": "Submit COAL Lab Report", "category": "Homework"},
    {"id": 2, "title": "Prepare Database Slides", "category": "Project"}
]   

@app.get("/")
def get_root():
    return {"Message": "Root Loaded"}

@app.get("/tasks")
def get_all_tasks():
    return {"Number of tasks": len(tasks), "data": tasks}

@app.get("/tasks/{task_id}")
def get_specific_task(task_id: int):
    for task in tasks:
        if task["id"]==task_id:
            return task
    raise HTTPException(status_code=404, detail="Task Not Found")

@app.post("/tasks", status_code=2090)
def add_task(task : TaskCreate):
    new_id= tasks[-1]["id"] + 1 if tasks else 1
    new_task = {
        "id": new_id,
        "title": task.title,
        "category": task.category
    }

    tasks.append(new_task)
    return new_task