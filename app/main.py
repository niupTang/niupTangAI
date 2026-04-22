from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from contextlib import asynccontextmanager
import asyncio
import logging

from app.core.database import init_db
from app.core.config import settings
from app.admin.site import site
from app.api.v1 import auth, user, tools, files, watermark
from app.workers.watermark_worker import worker_loop

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """应用生命周期管理"""
    # 启动时执行
    logger.info("应用启动中...")
    
    # 初始化数据库
    await init_db()
    logger.info("数据库初始化完成")
    
    # 导入admin注册
    from app.admin import user_admin, tool_admin, task_admin, file_admin
    
    # 启动Worker
    worker_task = asyncio.create_task(worker_loop(interval=5))
    logger.info("去水印Worker已启动")
    
    yield
    
    # 关闭时执行
    logger.info("应用关闭中...")
    worker_task.cancel()


# 创建FastAPI应用
app = FastAPI(
    title=settings.APP_NAME,
    description="AI工具箱API",
    version="0.1.0",
    lifespan=lifespan
)

# 挂载静态文件(上传目录)
app.mount("/uploads", StaticFiles(directory=settings.UPLOAD_DIR), name="uploads")

# 挂载API路由
app.include_router(auth.router, prefix="/api/v1")
app.include_router(user.router, prefix="/api/v1")
app.include_router(tools.router, prefix="/api/v1")
app.include_router(files.router, prefix="/api/v1")
app.include_router(watermark.router, prefix="/api/v1")

# 挂载Admin后台
site.mount_app(app)


@app.get("/")
async def root():
    """根路径"""
    return {
        "message": "欢迎使用AI工具箱",
        "docs": "/docs",
        "admin": "/admin"
    }


@app.get("/health")
async def health_check():
    """健康检查"""
    return {"status": "ok"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG
    )
