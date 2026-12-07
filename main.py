from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

app = FastAPI(title="Mini To-Do App")

tasks = []
next_id = 1


class Task(BaseModel):
    title: str = Field(min_length=1, max_length=100)


@app.get("/")
def home():
    return FileResponse(Path(__file__).with_name("index.html"))


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/tasks")
async def get_tasks():
    return tasks


@app.post("/tasks", status_code=201)
async def add_task(task: Task):
    global next_id
    title = task.title.strip()
    if not title:
        raise HTTPException(status_code=400, detail="Enter a task")
    new_task = {"id": next_id, "title": title}
    next_id += 1
    tasks.append(new_task)
    return new_task


@app.delete("/tasks/{task_id}")
async def delete_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return {"message": "Task deleted"}
    raise HTTPException(status_code=404, detail="Task not found")
