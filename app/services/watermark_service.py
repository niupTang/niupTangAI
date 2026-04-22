import httpx
from app.core.config import settings
from app.core.database import get_db
from app.models.file_record import FileRecord
from app.services.task_service import update_task_status
from sqlalchemy.ext.asyncio import AsyncSession
import os
import uuid
from pathlib import Path


async def process_watermark_task(
    task_id: int,
    source_file: FileRecord,
    mask_file: FileRecord,
    db: AsyncSession
):
    """处理去水印任务"""
    try:
        # 更新任务状态为处理中
        await update_task_status(task_id, "processing", db)
        
        # 调用第三方AI服务
        result_file_url = await call_watermark_api(
            source_file.file_url,
            mask_file.file_url
        )
        
        # 创建结果文件记录
        result_file = FileRecord(
            user_id=source_file.user_id,
            file_type="result",
            file_url=result_file_url
        )
        db.add(result_file)
        await db.flush()
        await db.refresh(result_file)
        
        # 更新任务状态为成功
        await update_task_status(
            task_id,
            "success",
            db,
            result_file_id=result_file.id
        )
        
    except Exception as e:
        # 更新任务状态为失败
        await update_task_status(
            task_id,
            "failed",
            db,
            error_message=str(e)
        )
        raise


async def call_watermark_api(source_url: str, mask_url: str) -> str:
    """调用第三方去水印API"""
    # 这里是示例实现,需要根据实际API调整
    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(
                settings.WATERMARK_API_URL,
                json={
                    "source_image": source_url,
                    "mask_image": mask_url
                },
                headers={
                    "Authorization": f"Bearer {settings.WATERMARK_API_KEY}"
                },
                timeout=30.0
            )
            response.raise_for_status()
            result = response.json()
            
            # 假设API返回结果URL
            result_url = result.get("result_image_url")
            
            if not result_url:
                raise ValueError("API未返回结果图片URL")
            
            return result_url
            
        except httpx.HTTPError as e:
            raise Exception(f"调用去水印API失败: {str(e)}")
