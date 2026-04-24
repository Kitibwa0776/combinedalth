from rest_framework import permissions, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Report
from .serializers import ReportSerializer


class ReportViewSet(viewsets.ModelViewSet):
    serializer_class = ReportSerializer
    permission_classes = [permissions.IsAuthenticated]
    search_fields = ["title", "project__name", "document_type", "status"]
    ordering_fields = ["created_at", "updated_at", "title"]
    filterset_fields = ["project", "status", "document_type"]

    def get_queryset(self):
        queryset = Report.objects.select_related("project", "reviewer", "uploaded_by")
        user = self.request.user
        if user.is_admin() or user.can_manage_projects():
            return queryset
        return queryset.filter(project__owner=user)

    def perform_create(self, serializer):
        serializer.save(uploaded_by=self.request.user)

    @action(detail=False, methods=["post"], url_path="upload")
    def upload(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(uploaded_by=request.user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
