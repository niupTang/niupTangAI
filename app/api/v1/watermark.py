from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.core.database import get_db
from app.models.user import User
from app.models.task_record import TaskRecord
from app.models.file_record import FileRecord
from app.schemas.task import TaskCreate, TaskResponse, TaskResult
from app.services.auth_service import get_current_user
from app.services.task_service import create_task, get_task_by_id
from app.services.file_service import get_file_by_id
from app.services.watermark_service import process_watermark_task

router = APIRouter(prefix="/watermark", tags=["去水印"])


@router.post("/tasks", response_model=TaskResponse)
async def create_watermark_task(
    task_data: TaskCreate,
    background_tasks: BackgroundTasks,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """创建去水印任务"""
    try:
        # 验证文件存在
        source_file = await get_file_by_id(task_data.source_file_id, db)
        mask_file = await get_file_by_id(task_data.mask_file_id, db)
        
        # 创建任务
        task = await create_task(
            user=current_user,
            tool_code=task_data.tool_code,
            source_file_id=task_data.source_file_id,
            mask_file_id=task_data.mask_file_id,
            db=db
        )
        
        # 添加异步任务到后台
        background_tasks.add_task(
            process_watermark_task,
            task.id,
            source_file,
            mask_file,
            db
        )
        
        return task
        
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/tasks/{task_id}", response_model=TaskResult)
async def get_task_status(
    task_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """查询任务状态"""
    try:
        task = await get_task_by_id(task_id, db)
        
        # 验证任务属于当前用户
        if task.user_id != current_user.id:
            raise HTTPException(status_code=403, detail="无权访问此任务")
        
        # 构建返回结果
        result_file_url = None
        if task.result_file_id:
            result_file = await get_file_by_id(task.result_file_id, db)
            result_file_url = result_file.file_url
        
        return TaskResult(
            task_id=task.id,
            status=task.status,
            result_file_url=result_file_url,
            error_message=task.error_message
        )
        
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
