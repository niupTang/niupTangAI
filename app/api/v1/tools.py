from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.core.database import get_db
from app.models.tool import Tool
from app.schemas.tool import ToolResponse
from typing import List

router = APIRouter(prefix="/tools", tags=["工具"])


@router.get("/", response_model=List[ToolResponse])
async def get_tools(db: AsyncSession = Depends(get_db)):
    """获取所有上架的工具列表"""
    result = await db.execute(
        select(Tool)
        .where(Tool.is_enabled == True)
        .order_by(Tool.sort.desc())
    )
    tools = result.scalars().all()
    return tools


@router.get("/recommended", response_model=List[ToolResponse])
async def get_recommended_tools(db: AsyncSession = Depends(get_db)):
    """获取推荐工具列表"""
    result = await db.execute(
        select(Tool)
        .where(Tool.is_enabled == True, Tool.is_recommended == True)
        .order_by(Tool.sort.desc())
    )
    tools = result.scalars().all()
    return tools
