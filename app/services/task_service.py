from app.core.database import get_db
from app.models.task_record import TaskRecord
from app.models.tool import Tool
from app.models.user import User
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from datetime import datetime


async def create_task(
    user: User,
    tool_code: str,
    source_file_id: int,
    mask_file_id: int,
    db: AsyncSession
) -> TaskRecord:
    """创建去水印任务"""
    # 检查工具是否存在且启用
    result = await db.execute(select(Tool).where(Tool.code == tool_code))
    tool = result.scalar_one_or_none()
    
    if not tool:
        raise ValueError("工具不存在")
    
    if not tool.is_enabled:
        raise ValueError("工具未上架")
    
    # 检查用户免费次数
    if user.free_quota <= 0:
        raise ValueError("免费次数已用完")
    
    # 创建任务记录
    task = TaskRecord(
        user_id=user.id,
        tool_code=tool_code,
        source_file_id=source_file_id,
        mask_file_id=mask_file_id,
        status="pending"
    )
    
    db.add(task)
    await db.flush()
    await db.refresh(task)
    
    # 扣减免费次数
    user.free_quota -= 1
    
    return task


async def get_task_by_id(task_id: int, db: AsyncSession) -> TaskRecord:
    """根据ID获取任务"""
    result = await db.execute(select(TaskRecord).where(TaskRecord.id == task_id))
    task = result.scalar_one_or_none()
    
    if not task:
        raise ValueError("任务不存在")
    
    return task


async def update_task_status(
    task_id: int,
    status: str,
    db: AsyncSession,
    error_message: str = None,
    result_file_id: int = None
):
    """更新任务状态"""
    task = await get_task_by_id(task_id, db)
    task.status = status
    
    if status == "processing" and not task.started_at:
        task.started_at = datetime.now()
    elif status in ["success", "failed"]:
        task.finished_at = datetime.now()
    
    if error_message:
        task.error_message = error_message
    
    if result_file_id:
        task.result_file_id = result_file_id
    
    await db.flush()
    await db.refresh(task)
    
    return task
