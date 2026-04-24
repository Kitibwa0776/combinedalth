from django.contrib import admin
from .models import ComplianceResult, RuleResult


@admin.register(ComplianceResult)
class ComplianceResultAdmin(admin.ModelAdmin):
    list_display = ("project", "report", "overall_score", "compliance_level", "analyzed_by", "created_at")
    search_fields = ("project__name", "report__title")
    list_filter = ("compliance_level", "parc_version")


@admin.register(RuleResult)
class RuleResultAdmin(admin.ModelAdmin):
    list_display = ("rule_id", "compliance_result", "passed", "criticality")
    search_fields = ("rule_id", "rule_description")
    list_filter = ("passed", "criticality")
