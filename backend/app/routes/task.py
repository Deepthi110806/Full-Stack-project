from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import models, schemas, database, auth

router = APIRouter()

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/tasks")
def create_task(task: schemas.TaskCreate, db: Session = Depends(get_db), api_key: str = Depends(auth.verify_api_key)):
    new_task = models.Task(title=task.title, description=task.description)
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return {"msg": "Task created", "id": new_task.id, "title": new_task.title}

@router.get("/tasks")
def get_tasks(db: Session = Depends(get_db), api_key: str = Depends(auth.verify_api_key)):
    return db.query(models.Task).all()