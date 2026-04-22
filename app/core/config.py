from pydantic_settings import BaseSettings
from dotenv import load_dotenv
import os

load_dotenv()


class Settings(BaseSettings):
    """应用配置"""
    DATABASE_URL: str = "sqlite+aiosqlite:///./ai_toolbox.db"
    REDIS_URL: str = "redis://localhost:6379/0"
    SECRET_KEY: str = "ai-toolbox-secret-key-2026"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440
    UPLOAD_DIR: str = "uploads"
    MAX_FILE_SIZE: int = 10485760  # 10MB
    WATERMARK_API_URL: str = "https://api.example.com/remove-watermark"
    WATERMARK_API_KEY: str = ""
    DEBUG: bool = True
    APP_NAME: str = "AI工具箱"

    class Config:
        env_file = ".env"


settings = Settings()
