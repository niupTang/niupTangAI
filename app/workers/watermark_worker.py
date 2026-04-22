import asyncio
from app.core.database import async_session_factory
from app.models.task_record import TaskRecord
from app.models.file_record import FileRecord
from app.services.watermark_service import process_watermark_task
from sqlalchemy import select
import logging

logger = logging.getLogger(__name__)


async def process_pending_tasks():
    """处理等待中的任务"""
    async with async_session_factory() as db:
        try:
            # 查询所有pending状态的任务
            result = await db.execute(
                select(TaskRecord).where(TaskRecord.status == "pending")
            )
            pending_tasks = result.scalars().all()
            
            for task in pending_tasks:
                try:
                    # 获取源文件和mask文件
                    source_file_result = await db.execute(
                        select(FileRecord).where(FileRecord.id == task.source_file_id)
                    )
                    source_file = source_file_result.scalar_one_or_none()
                    
                    mask_file_result = await db.execute(
                        select(FileRecord).where(FileRecord.id == task.mask_file_id)
                    )
                    mask_file = mask_file_result.scalar_one_or_none()
                    
                    if not source_file or not mask_file:
                        logger.error(f"任务 {task.id} 的文件不存在")
                        continue
                    
                    # 处理任务
                    await process_watermark_task(
                        task.id,
                        source_file,
                        mask_file,
                        db
                    )
                    
                    logger.info(f"任务 {task.id} 处理完成")
                    
                except Exception as e:
                    logger.error(f"任务 {task.id} 处理失败: {str(e)}")
                    
        except Exception as e:
            logger.error(f"查询pending任务失败: {str(e)}")


async def worker_loop(interval: int = 5):
    """Worker循环,定期处理任务"""
    logger.info("去水印Worker启动")
    
    while True:
        try:
            await process_pending_tasks()
        except Exception as e:
            logger.error(f"Worker执行异常: {str(e)}")
        
        await asyncio.sleep(interval)
