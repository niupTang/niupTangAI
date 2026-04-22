from sqlalchemy import Column, String, Integer, ForeignKey
from app.models.base import Base, BaseModel


class FileRecord(Base, BaseModel):
    """文件记录表"""
    __tablename__ = "file_record"

    user_id = Column(Integer, ForeignKey("user.id"), nullable=False, index=True, comment="用户ID")
    file_type = Column(String(32), nullable=False, comment="文件类型: source, mask, result")
    file_url = Column(String(512), nullable=False, comment="文件URL")
    file_size = Column(Integer, comment="文件大小(字节)")
    width = Column(Integer, comment="宽度")
    height = Column(Integer, comment="高度")
