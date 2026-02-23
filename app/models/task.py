from sqlalchemy import Column, String, DateTime
from datetime import datetime
from app.core.database import Base

class Task(Base):
    __tablename__ = "tasks"

    id = Column(String, primary_key=True, index=True)
    file_name = Column(String, index=True)
    status = Column(String, index=True, default="Pending")
    created_at = Column(DateTime, default=datetime.utcnow)
    error_message = Column(String, nullable=True)
