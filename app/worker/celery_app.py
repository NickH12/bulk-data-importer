from celery import Celery
from app.core.config import settings
from app.core.database import SessionLocal
from app.models.task import Task


celery_app = Celery("worker", broker=settings.CELERY_BROKER_URL, backend=settings.CELERY_RESULT_BACKEND)

@celery_app.task(name="process_file_task")
def process_file_task(task_id:str, file_name:str):
    from time import sleep
    
    with SessionLocal() as db:  # create a new database session using a context manager
        task = db.query(Task).filter(Task.id == task_id).first() # query the task from the database using the provided task ID
        
        if not task:
            return f"Task with ID {task_id} not found in the database, cannot process file {file_name}." # return an error message if the task is not found in the database
        
        try:
            # Simulate file processing logic here, for example, reading the file and importing data into the database
            # You can replace this with actual file processing code as needed
            print(f"Processing file {file_name} for task {task_id}...")
            sleep(10) # simulate time-consuming processing
            print(f"Finished processing file {file_name} for task {task_id}.")
        
        except Exception as e:
            task.status = "Failed" # update the task status to "Failed" if an error occurs during processing
            task.error_message = str(e) # store the error message in the database for debugging purposes
            db.commit() # commit the transaction to save the updated status and error message in the database
            return f"Failed to process file {file_name} for task {task_id} due to error: {str(e)}"

        task.status = "Complete" # update the task status to "Complete"
        db.commit() # commit the transaction to save the updated status in the database
        return f"Successfully processed file {file_name} for task {task_id}, status updated to complete."
    