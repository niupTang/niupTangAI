from fastapi_amis_admin.admin.settings import Settings
from fastapi_amis_admin.admin.site import AdminSite
from app.core.config import settings as app_settings

# 创建AdminSite实例
site = AdminSite(
    settings=Settings(
        database_url_async=app_settings.DATABASE_URL,
        debug=app_settings.DEBUG
    )
)
