from fastapi import APIRouter, Depends, UploadFile, File
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.models.user import User
from app.schemas.file import FileResponse
from app.services.auth_service import get_current_user
from app.services.file_service import save_upload_file

router = APIRouter(prefix="/files", tags=["文件"])


@router.post("/upload", response_model=FileResponse)
async def upload_file(
    file: UploadFile = File(...),
    file_type: str = "source",
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """上传文件"""
    try:
        file_record = await save_upload_file(
            upload_file=file,
            user_id=current_user.id,
            file_type=file_type,
            db=db
        )
        return file_record
    except ValueError as e:
        from fastapi import HTTPException
        raise HTTPException(status_code=400, detail=str(e))
