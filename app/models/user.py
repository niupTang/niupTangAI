from sqlalchemy import Column, String, Integer, SmallInteger
from app.models.base import Base, BaseModel


class User(Base, BaseModel):
    """用户表"""
    __tablename__ = "user"

    openid = Column(String(64), unique=True, nullable=False, index=True, comment="微信openid")
    nickname = Column(String(64), comment="昵称")
    avatar = Column(String(255), comment="头像URL")
    status = Column(SmallInteger, default=1, comment="状态: 0-禁用, 1-启用")
    free_quota = Column(Integer, default=3, comment="每日免费次数")
