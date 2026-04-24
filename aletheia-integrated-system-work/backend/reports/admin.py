from django.contrib import admin
from .models import Report


@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = ("title", "project", "document_type", "status", "uploaded_by", "created_at")
    search_fields = ("title", "project__name", "filename")
    list_filter = ("status", "document_type")
