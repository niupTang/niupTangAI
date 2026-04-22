from fastapi_amis_admin import admin
from app.models.tool import Tool
from app.admin.site import site


@site.register_admin
class ToolAdmin(admin.ModelAdmin):
    page_schema = '工具管理'
    model = Tool
    
    # 配置列表展示字段
    list_display = [
        Tool.id, Tool.code, Tool.name, Tool.is_enabled, 
        Tool.is_recommended, Tool.sort, Tool.daily_free_limit, Tool.created_at
    ]
    
    # 配置搜索字段
    search_fields = [Tool.code, Tool.name]
    
    # 配置表单字段
    form_fields = [
        Tool.code, Tool.name, Tool.icon, Tool.description,
        Tool.is_enabled, Tool.is_recommended, Tool.sort, Tool.daily_free_limit
    ]
