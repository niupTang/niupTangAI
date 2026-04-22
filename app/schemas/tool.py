from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class ToolBase(BaseModel):
    code: str
    name: str
    icon: Optional[str] = None
    description: Optional[str] = None
    is_enabled: bool = True
    is_recommended: bool = False
    sort: int = 0
    daily_free_limit: int = 3


class ToolCreate(ToolBase):
    pass


class ToolUpdate(BaseModel):
    name: Optional[str] = None
    icon: Optional[str] = None
    description: Optional[str] = None
    is_enabled: Optional[bool] = None
    is_recommended: Optional[bool] = None
    sort: Optional[int] = None
    daily_free_limit: Optional[int] = None


class ToolResponse(ToolBase):
    id: int
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True
