from sqlalchemy import Column, String, Integer, SmallInteger, Text, DateTime, ForeignKey
from app.models.base import Base, BaseModel


class TaskRecord(Base, BaseModel):
    """任务记录表"""
    __tablename__ = "task_record"

    user_id = Column(Integer, ForeignKey("user.id"), nullable=False, index=True, comment="用户ID")
    tool_code = Column(String(64), nullable=False, index=True, comment="工具类型")
    source_file_id = Column(Integer, ForeignKey("file_record.id"), comment="原图文件ID")
    mask_file_id = Column(Integer, ForeignKey("file_record.id"), comment="mask文件ID")
    result_file_id = Column(Integer, ForeignKey("file_record.id"), comment="结果文件ID")
    status = Column(String(32), default="pending", comment="任务状态: pending, processing, success, failed")
    error_message = Column(Text, comment="失败原因")
    started_at = Column(DateTime, comment="开始处理时间")
    finished_at = Column(DateTime, comment="完成时间")
