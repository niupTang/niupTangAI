from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class TaskCreate(BaseModel):
    tool_code: str
    source_file_id: int
    mask_file_id: int


class TaskResponse(BaseModel):
    id: int
    user_id: int
    tool_code: str
    source_file_id: Optional[int] = None
    mask_file_id: Optional[int] = None
    result_file_id: Optional[int] = None
    status: str
    error_message: Optional[str] = None
    started_at: Optional[datetime] = None
    finished_at: Optional[datetime] = None
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class TaskResult(BaseModel):
    task_id: int
    status: str
    result_file_url: Optional[str] = None
    error_message: Optional[str] = None
