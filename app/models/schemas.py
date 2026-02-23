from pydantic import BaseModel
from datetime import datetime

class TaskResponse(BaseModel):
    id: str
    file_name: str
    status: str
    created_at: datetime
    error_message: str | None = None

    class Config:
        from_attributes = True