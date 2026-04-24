from django.contrib import admin
from .models import Project


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("project_code", "name", "company", "status", "compliance_score", "owner")
    search_fields = ("project_code", "name", "company", "location", "owner__email")
    list_filter = ("status", "risk_level", "phase")
