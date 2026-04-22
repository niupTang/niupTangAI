from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.core.database import get_db
from app.core.security import create_access_token
from app.models.user import User
from app.schemas.user import UserLogin, UserResponse
import hashlib
import time

router = APIRouter(prefix="/auth", tags=["认证"])


@router.post("/login", response_model=dict)
async def login(login_data: UserLogin, db: AsyncSession = Depends(get_db)):
    """
    微信登录
    注意: MVP版本简化处理,实际应该调用微信API获取openid
    """
    # MVP: 使用code的hash作为openid模拟
    openid = hashlib.md5(f"{login_data.code}{time.time()}".encode()).hexdigest()
    
    # 查找或创建用户
    result = await db.execute(select(User).where(User.openid == openid))
    user = result.scalar_one_or_none()
    
    if not user:
        # 创建新用户
        user = User(
            openid=openid,
            nickname=f"用户{openid[:8]}",
            status=1,
            free_quota=3
        )
        db.add(user)
        await db.flush()
        await db.refresh(user)
    
    # 生成token
    access_token = create_access_token(data={"user_id": user.id})
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": UserResponse.model_validate(user)
    }
