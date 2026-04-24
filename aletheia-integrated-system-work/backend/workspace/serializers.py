from django.contrib.auth import get_user_model
from rest_framework import serializers
from .models import HelpArticle, Notification, UserPreference

User = get_user_model()


class NotificationSerializer(serializers.ModelSerializer):
    time = serializers.SerializerMethodField()

    class Meta:
        model = Notification
        fields = ["id", "title", "message", "category", "is_read", "time", "created_at"]
        read_only_fields = ["id", "time", "created_at"]

    def get_time(self, obj):
        return obj.created_at.strftime("%Y-%m-%d %H:%M")


class UserPreferenceSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserPreference
        fields = [
            "notification_email",
            "default_review_mode",
            "enable_compliance_reminders",
            "show_analytics_on_dashboard",
            "require_manager_approval_before_export",
        ]


class HelpArticleSerializer(serializers.ModelSerializer):
    class Meta:
        model = HelpArticle
        fields = ["id", "title", "body"]


class TeamMemberSerializer(serializers.ModelSerializer):
    name = serializers.CharField(source="full_name", read_only=True)
    department = serializers.SerializerMethodField()
    status = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ["id", "name", "email", "role", "company", "department", "status"]

    def get_department(self, obj):
        mapping = {
            "admin": "Platform Operations",
            "compliance_officer": "Field Compliance",
            "project_manager": "Exploration Programs",
            "auditor": "Independent Assurance",
            "viewer": "Stakeholder Access",
        }
        return mapping.get(obj.role, "Operations")

    def get_status(self, obj):
        mapping = {
            "admin": "Available",
            "compliance_officer": "Reviewing",
            "project_manager": "Available",
            "auditor": "Remote",
            "viewer": "Available",
        }
        return mapping.get(obj.role, "Available")
