from rest_framework import serializers
from .models import Project


class ProjectSerializer(serializers.ModelSerializer):
    reports = serializers.IntegerField(source="report_count", read_only=True)
    projectId = serializers.UUIDField(source="id", read_only=True)
    projectCode = serializers.CharField(source="project_code")
    mineral = serializers.CharField(source="mineral_type")
    complianceScore = serializers.IntegerField(source="compliance_score")
    riskLevel = serializers.CharField(source="risk_level")
    pendingActions = serializers.IntegerField(source="pending_actions")
    lastUpdated = serializers.DateField(source="updated_at", read_only=True)
    owner = serializers.CharField(source="owner_name", read_only=True)
    keyFindings = serializers.ListField(source="key_findings", child=serializers.CharField(), required=False)

    class Meta:
        model = Project
        fields = [
            "id",
            "projectId",
            "projectCode",
            "name",
            "company",
            "location",
            "phase",
            "mineral",
            "description",
            "summary",
            "status",
            "riskLevel",
            "complianceScore",
            "reports",
            "pendingActions",
            "lastUpdated",
            "owner",
            "keyFindings",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at", "reports", "owner", "lastUpdated"]

    def create(self, validated_data):
        key_findings = validated_data.pop("key_findings", [])
        project = Project.objects.create(owner=self.context["request"].user, key_findings=key_findings, **validated_data)
        return project
