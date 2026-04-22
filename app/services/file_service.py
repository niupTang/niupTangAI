import os
import uuid
from pathlib import Path
from fastapi import UploadFile
from app.core.config import settings
from app.core.database import get_db
from app.models.file_record import FileRecord
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select


async def save_upload_file(
    upload_file: UploadFile,
    user_id: int,
    file_type: str,
    db: AsyncSession
) -> FileRecord:
    """保存上传的文件"""
    # 生成唯一文件名
    file_extension = os.path.splitext(upload_file.filename)[1]
    unique_filename = f"{uuid.uuid4()}{file_extension}"
    
    # 确保上传目录存在
    upload_dir = Path(settings.UPLOAD_DIR)
    upload_dir.mkdir(exist_ok=True)
    
    # 保存文件
    file_path = upload_dir / unique_filename
    content = await upload_file.read()
    
    # 检查文件大小
    if len(content) > settings.MAX_FILE_SIZE:
        raise ValueError(f"文件大小超过限制({settings.MAX_FILE_SIZE / 1024 / 1024}MB)")
    
    with open(file_path, "wb") as f:
        f.write(content)
    
    # 创建文件记录
    file_url = f"/uploads/{unique_filename}"
    file_record = FileRecord(
        user_id=user_id,
        file_type=file_type,
        file_url=file_url,
        file_size=len(content)
    )
    
    db.add(file_record)
    await db.flush()
    await db.refresh(file_record)
    
    return file_record


async def get_file_by_id(file_id: int, db: AsyncSession) -> FileRecord:
    """根据ID获取文件记录"""
    result = await db.execute(select(FileRecord).where(FileRecord.id == file_id))
    file_record = result.scalar_one_or_none()
    
    if not file_record:
        raise ValueError("文件不存在")
    
    return file_record
