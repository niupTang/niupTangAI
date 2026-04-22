from sqlalchemy import Column, String, Text, Integer, SmallInteger, Boolean
from app.models.base import Base, BaseModel


class Tool(Base, BaseModel):
    """工具表"""
    __tablename__ = "tool"

    code = Column(String(64), unique=True, nullable=False, index=True, comment="工具编码")
    name = Column(String(128), nullable=False, comment="工具名称")
    icon = Column(String(255), comment="图标URL")
    description = Column(Text, comment="工具描述")
    is_enabled = Column(Boolean, default=True, comment="是否上架")
    is_recommended = Column(Boolean, default=False, comment="是否推荐")
    sort = Column(Integer, default=0, comment="排序值")
    daily_free_limit = Column(Integer, default=3, comment="每日免费次数")
