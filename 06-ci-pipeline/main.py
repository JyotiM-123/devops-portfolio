from fastapi import FastAPI

app = FastAPI()

tasks = []

@app.get("/")
def root():
    return {"message": "Week 2 CI Pipeline Project"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/tasks")
def list_tasks():
    return tasks

@app.post("/tasks", status_code=201)
def create_task(task: dict):
    tasks.append(task)
    return task
