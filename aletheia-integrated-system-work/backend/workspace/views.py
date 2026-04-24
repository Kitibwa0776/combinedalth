from django.contrib.auth import get_user_model
from django.db.models import Avg, Count, Q, Sum
from rest_framework import generics, permissions, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView

from compliance.models import ComplianceResult
from projects.models import Project
from reports.models import Report
from .models import HelpArticle, Notification, UserPreference
from .serializers import HelpArticleSerializer, NotificationSerializer, TeamMemberSerializer, UserPreferenceSerializer

User = get_user_model()


class NotificationViewSet(viewsets.ModelViewSet):
    serializer_class = NotificationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        queryset = Notification.objects.all()
        if user.is_admin():
            return queryset
        return queryset.filter(user=user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=True, methods=["post"], url_path="mark-read")
    def mark_read(self, request, pk=None):
        notification = self.get_object()
        notification.is_read = True
        notification.save(update_fields=["is_read"])
        return Response({"message": "Notification marked as read."})


class UserPreferenceView(generics.RetrieveUpdateAPIView):
    serializer_class = UserPreferenceSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        preference, _ = UserPreference.objects.get_or_create(
            user=self.request.user,
            defaults={"notification_email": self.request.user.email},
        )
        return preference


class HelpArticleListView(generics.ListAPIView):
    serializer_class = HelpArticleSerializer
    permission_classes = [permissions.IsAuthenticated]
    queryset = HelpArticle.objects.filter(is_published=True)


class TeamListView(generics.ListAPIView):
    serializer_class = TeamMemberSerializer
    permission_classes = [permissions.IsAuthenticated]
    queryset = User.objects.all().order_by("first_name", "last_name")


class AnalyticsSummaryView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        queryset = Project.objects.all()
        user = request.user
        if not (user.is_admin() or user.can_manage_projects()):
            queryset = queryset.filter(owner=user)

        total = queryset.count() or 1
        buckets = []
        for label in ["Compliant", "Needs Review", "In Progress", "Critical"]:
            count = queryset.filter(status=label).count()
            buckets.append({"label": label, "value": round((count / total) * 100)})
        return Response(buckets)


class DashboardView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        projects = Project.objects.select_related("owner")
        notifications = Notification.objects.all()
        user = request.user
        if not (user.is_admin() or user.can_manage_projects()):
            projects = projects.filter(owner=user)
            notifications = notifications.filter(user=user)

        total_projects = projects.count()
        avg_score = round(projects.aggregate(avg=Avg("compliance_score"))["avg"] or 0)
        compliant_projects = projects.filter(status="Compliant").count()
        critical_projects = projects.filter(status="Critical").count()
        pending_actions = projects.aggregate(total=Sum("pending_actions"))["total"] or 0

        priority_projects = [
            {
                "id": str(project.id),
                "name": project.name,
                "location": project.location,
                "phase": project.phase,
                "status": project.status,
                "complianceScore": project.compliance_score,
            }
            for project in projects.order_by("compliance_score")[:3]
        ]
        recent_notifications = NotificationSerializer(notifications[:5], many=True).data
        return Response(
            {
                "stats": {
                    "totalProjects": total_projects,
                    "averageCompliance": avg_score,
                    "compliantProjects": compliant_projects,
                    "criticalProjects": critical_projects,
                    "pendingActions": pending_actions,
                },
                "priorityProjects": priority_projects,
                "notifications": recent_notifications,
            }
        )
