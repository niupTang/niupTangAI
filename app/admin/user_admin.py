from fastapi_amis_admin import admin
from fastapi_amis_admin.models import Field
from app.models.user import User
from app.admin.site import site


@site.register_admin
class UserAdmin(admin.ModelAdmin):
    page_schema = '用户管理'
    model = User
    
    # 配置列表展示字段
    list_display = [User.id, User.openid, User.nickname, User.status, User.free_quota, User.created_at]
    
    # 配置搜索字段
    search_fields = [User.openid, User.nickname]
    
    # 配置表单字段
    form_fields = [User.nickname, User.status, User.free_quota]
