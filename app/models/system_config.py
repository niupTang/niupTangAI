from sqlalchemy import Column, String, Text
from app.models.base import Base, BaseModel


class SystemConfig(Base, BaseModel):
    """系统配置表"""
    __tablename__ = "system_config"

    config_key = Column(String(128), unique=True, nullable=False, index=True, comment="配置键")
    config_value = Column(Text, comment="配置值")
    description = Column(String(255), comment="说明")
