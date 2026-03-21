from django.contrib import admin
from .models import Vent

@admin.register(Vent)
class VentAdmin(admin.ModelAdmin):
    list_display = ['created_at', 'content_preview']
    list_filter = ['created_at']
    search_fields = ['content']
    readonly_fields = ['created_at']
    
    def content_preview(self, obj):
        return obj.content[:100] + '...' if len(obj.content) > 100 else obj.content
    content_preview.short_description = 'Content'
