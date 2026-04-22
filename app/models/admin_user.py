from sqlalchemy import Column, String, SmallInteger
from app.models.base import Base, BaseModel
from passlib.hash import bcrypt


class AdminUser(Base, BaseModel):
    """管理员表"""
    __tablename__ = "admin_user"

    username = Column(String(64), unique=True, nullable=False, index=True, comment="用户名")
    password_hash = Column(String(128), nullable=False, comment="密码哈希")
    status = Column(SmallInteger, default=1, comment="状态: 0-禁用, 1-启用")

    def verify_password(self, password: str) -> bool:
        """验证密码"""
        return bcrypt.verify(password, self.password_hash)

    @staticmethod
    def hash_password(password: str) -> str:
        """密码加密"""
        return bcrypt.hash(password)
