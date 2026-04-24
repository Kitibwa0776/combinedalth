from django.contrib import admin
from .models import AuditLog


@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    list_display = ("action", "resource_type", "user", "created_at")
    search_fields = ("action", "resource_type", "resource_id", "user__email")
