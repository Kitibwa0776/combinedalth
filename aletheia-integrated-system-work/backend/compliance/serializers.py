from rest_framework import serializers
from .models import ComplianceResult, RuleResult


class RuleResultSerializer(serializers.ModelSerializer):
    class Meta:
        model = RuleResult
        fields = [
            "id",
            "rule_id",
            "rule_description",
            "passed",
            "score",
            "criticality",
            "evidence_found",
            "failure_reason",
            "recommendations",
            "created_at",
            "updated_at",
        ]


class ComplianceResultSerializer(serializers.ModelSerializer):
    projectName = serializers.CharField(source="project.name", read_only=True)
    reportTitle = serializers.CharField(source="report.title", read_only=True)
    analyzerName = serializers.CharField(source="analyzed_by.full_name", read_only=True)
    overallScore = serializers.FloatField(source="overall_score", read_only=True)
    complianceLevel = serializers.CharField(source="compliance_level", read_only=True)
    totalRulesChecked = serializers.IntegerField(source="total_rules_checked", read_only=True)
    rulesPassed = serializers.IntegerField(source="rules_passed", read_only=True)
    rulesFailed = serializers.IntegerField(source="rules_failed", read_only=True)
    criticalFailures = serializers.IntegerField(source="critical_failures", read_only=True)
    passRate = serializers.FloatField(source="pass_rate", read_only=True)
    ruleResults = RuleResultSerializer(source="rule_results", many=True, read_only=True)

    class Meta:
        model = ComplianceResult
        fields = [
            "id",
            "project",
            "projectName",
            "report",
            "reportTitle",
            "parc_version",
            "overallScore",
            "complianceLevel",
            "totalRulesChecked",
            "rulesPassed",
            "rulesFailed",
            "criticalFailures",
            "analyzerName",
            "detailed_results",
            "recommendations",
            "passRate",
            "ruleResults",
            "created_at",
            "updated_at",
        ]
        read_only_fields = fields
