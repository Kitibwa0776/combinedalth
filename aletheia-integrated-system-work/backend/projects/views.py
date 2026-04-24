from rest_framework import permissions, viewsets
from .models import Project
from .serializers import ProjectSerializer


class ProjectViewSet(viewsets.ModelViewSet):
    serializer_class = ProjectSerializer
    permission_classes = [permissions.IsAuthenticated]
    search_fields = ["name", "company", "location", "project_code", "mineral_type"]
    ordering_fields = ["updated_at", "created_at", "name", "compliance_score"]
    filterset_fields = ["status", "risk_level", "phase"]

    def get_queryset(self):
        queryset = Project.objects.select_related("owner")
        user = self.request.user
        if user.is_admin() or user.can_manage_projects():
            return queryset
        return queryset.filter(owner=user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
