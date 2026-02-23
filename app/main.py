# main FastAPI application setup and configuration
from fastapi import FastAPI
from app.core.database import engine, Base
from app.api import tasks as tasks_router


app = FastAPI(title="Bulk Data Importer",
               description="API for importing bulk data from CSV files into PostgreSQL using FastAPI and Celery")


Base.metadata.create_all(bind=engine) # create database tables based on the defined models with sqlalchemy

app.include_router(tasks_router.router) # include the API router for task-related endpoints

#simple health check
@app.get("/health")
def health_check():
    return {"message": "API is healthy and running!"} # return a simple message to indicate that the API is up and running
