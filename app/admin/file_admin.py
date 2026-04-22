from fastapi_amis_admin import admin
from app.models.file_record import FileRecord
from app.admin.site import site


@site.register_admin
class FileAdmin(admin.ModelAdmin):
    page_schema = '文件记录管理'
    model = FileRecord
    
    # 配置列表展示字段
    list_display = [
        FileRecord.id, FileRecord.user_id, FileRecord.file_type,
        FileRecord.file_url, FileRecord.file_size, FileRecord.created_at
    ]
    
    # 配置搜索字段
    search_fields = [FileRecord.file_type, FileRecord.file_url]
    
    # 配置过滤字段
    list_filter = [FileRecord.file_type]
    
    # 只读字段
    readonly_fields = [
        FileRecord.id, FileRecord.user_id, FileRecord.file_type,
        FileRecord.file_url, FileRecord.file_size,
        FileRecord.width, FileRecord.height
    ]
