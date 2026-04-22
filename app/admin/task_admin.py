from fastapi_amis_admin import admin
from app.models.task_record import TaskRecord
from app.admin.site import site


@site.register_admin
class TaskAdmin(admin.ModelAdmin):
    page_schema = '任务记录管理'
    model = TaskRecord
    
    # 配置列表展示字段
    list_display = [
        TaskRecord.id, TaskRecord.user_id, TaskRecord.tool_code,
        TaskRecord.status, TaskRecord.started_at, TaskRecord.finished_at,
        TaskRecord.error_message, TaskRecord.created_at
    ]
    
    # 配置搜索字段
    search_fields = [TaskRecord.tool_code]
    
    # 配置过滤字段
    list_filter = [TaskRecord.status, TaskRecord.tool_code]
    
    # 只读字段
    readonly_fields = [
        TaskRecord.id, TaskRecord.user_id, TaskRecord.tool_code,
        TaskRecord.source_file_id, TaskRecord.mask_file_id,
        TaskRecord.result_file_id, TaskRecord.status,
        TaskRecord.error_message, TaskRecord.started_at, TaskRecord.finished_at
    ]
