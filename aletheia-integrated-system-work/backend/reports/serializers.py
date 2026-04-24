from django.contrib.auth import get_user_model
from rest_framework import serializers
from .models import Report

User = get_user_model()


class ReportSerializer(serializers.ModelSerializer):
    projectName = serializers.CharField(source="project.name", read_only=True)
    reviewerName = serializers.CharField(source="reviewer.full_name", read_only=True)
    uploadedBy = serializers.CharField(source="uploaded_by.full_name", read_only=True)
    fileSize = serializers.IntegerField(source="file_size", read_only=True)
    submissionNotes = serializers.CharField(source="submission_notes", required=False, allow_blank=True)
    documentType = serializers.CharField(source="document_type", required=False, allow_blank=True)
    dueDate = serializers.DateField(source="due_date", required=False, allow_null=True)

    class Meta:
        model = Report
        fields = [
            "id",
            "project",
            "projectName",
            "title",
            "documentType",
            "submissionNotes",
            "reviewer",
            "reviewerName",
            "dueDate",
            "file",
            "filename",
            "fileSize",
            "status",
            "uploadedBy",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "filename", "fileSize", "uploadedBy", "created_at", "updated_at"]

    def validate_reviewer(self, value):
        if value and not User.objects.filter(id=value.id).exists():
            raise serializers.ValidationError("Reviewer not found.")
        return value
