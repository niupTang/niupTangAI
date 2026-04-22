from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class UserBase(BaseModel):
    openid: str
    nickname: Optional[str] = None
    avatar: Optional[str] = None
    status: int = 1
    free_quota: int = 3


class UserCreate(UserBase):
    pass


class UserUpdate(BaseModel):
    nickname: Optional[str] = None
    avatar: Optional[str] = None
    status: Optional[int] = None
    free_quota: Optional[int] = None


class UserResponse(UserBase):
    id: int
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class UserLogin(BaseModel):
    code: str  # 微信登录code
