# api endpoints and request handling for the application
import uuid
from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import SessionLocal
from app.models.task import Task
from app.models.schemas import TaskResponse
from app.worker.celery_app import process_file_task

router = APIRouter()

def get_dbs():
    db = SessionLocal() # create a new database session
    try:
        yield db # yield the session for use in API endpoints
    finally:
        db.close() # ensure the session is closed after use


@router.get("/tasks/{task_id}", response_model=TaskResponse)
def get_task_status(task_id: str, db: Session = Depends(get_dbs)):
    task = db.query(Task).filter(Task.id == task_id).first() # query the task from the database using the provided task ID
    if task:
        return task # return the task information as a response to the client
    else:
        #raise error 404 if task not found in the database
        raise HTTPException(status_code=404, detail=f"Task with ID {task_id} not found.")

@router.post("/upload", response_model=TaskResponse)
def upload_file(file: UploadFile = File(...), db: Session = Depends(get_dbs)):
    # generate a unique task ID for the uploaded file
    task_id = str(uuid.uuid4())
    # create a new task record in the database with status "Pending"
    task = Task(id=task_id, file_name=file.filename, status="Pending")
    db.add(task) # add the task to the database session
    db.commit() # commit the transaction to save the task in the database
    db.refresh(task) # refresh the task instance to get the updated data from the database

    process_file_task.delay(task_id, file.filename) # enqueue the file processing task to be executed asynchronously by Celery
    return task # return the task information as a response to the client

