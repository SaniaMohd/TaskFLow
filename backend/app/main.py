from fastapi import FastAPI
from sqlalchemy.orm import Session
from fastapi import HTTPException

from .database import engine, SessionLocal
from .models import Base, Task
from .schemas import TaskCreate
app = FastAPI()

@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"message": "Task Manager API running"}


@app.get("/tasks")
def get_tasks():
    db: Session = SessionLocal()
    tasks = db.query(Task).all()
    return tasks


@app.post("/tasks")
def create_task(task: TaskCreate):
    db: Session = SessionLocal()

    new_task = Task(
    title=task.title,
    status=task.status
)

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task

@app.put("/tasks/{task_id}")
def update_task(task_id: int, task: TaskCreate):
    db = SessionLocal()
    try:
        db_task = db.query(Task).filter(Task.id == task_id).first()

        if not db_task:
            raise HTTPException(status_code=404, detail="Task not found")

        db_task.title = task.title
        db_task.status = task.status

        db.commit()
        db.refresh(db_task)

        return db_task
    finally:
        db.close()
        
        
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    db = SessionLocal()
    try:
        db_task = db.query(Task).filter(Task.id == task_id).first()

        if not db_task:
            raise HTTPException(status_code=404, detail="Task not found")

        db.delete(db_task)
        db.commit()

        return {"message": "Task deleted successfully"}
    finally:
        db.close()