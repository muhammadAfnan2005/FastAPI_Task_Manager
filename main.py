from fastapi import FastAPI, Depends, HTTPException, status, Form
from sqlalchemy.orm import Session 
import models
from database import engine, get_db
from pydantic import BaseModel

models.Base.metadata.create_all(bind = engine)

app = FastAPI(title = "Mini Task Manager")

@app.post("/tasks", status_code=201)
def create_task(
    title:str = Form(...,description="Type your task title here"),
    description:str = Form(None, description = "Type your description here (optional)"),
    db:Session = Depends(get_db)
):
    new_task = models.db_task(title = title, description=description)

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return ({"message":"Success! Task created.", "task": new_task})

@app.get("/tasks")
def get_all_tasks(db: Session = Depends(get_db)):
    tasks = db.query(models.db_task).all()
    return tasks

@app.get("/tasks/{tasks_id}")
def get_single_task(task_id: int, db:Session = Depends(get_db)):
    task = db.query(models.db_task).filter(models.db_task.id == task_id).first()

    if not task:
        raise HTTPException(status_code=404, detail=f"Task with ID {task_id} not found.")
    return task

@app.delete("/task/{task_id}")
def delete_task(task_id: int, db:Session = Depends(get_db)):
    task = db.query(models.db_task).filter(models.db_taks.id==task_id).first()

    if not task:
        raise HTTPException(Status_code = 404, detail = f"Cannot delete. Task with ID {task_id} not found.")
    
    db.delete(task)
    db.commit()
    return{"message": f"Task with ID {task_id} has been deleted."}