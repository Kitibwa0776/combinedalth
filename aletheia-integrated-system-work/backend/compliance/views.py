from rest_framework import permissions, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from projects.models import Project
from reports.models import Report
from .models import ComplianceResult, RuleResult
from .serializers import ComplianceResultSerializer


class ComplianceResultViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = ComplianceResultSerializer
    permission_classes = [permissions.IsAuthenticated]
    search_fields = ["project__name", "report__title", "compliance_level"]
    ordering_fields = ["created_at", "overall_score"]
    filterset_fields = ["project", "report", "compliance_level"]

    def get_queryset(self):
        queryset = ComplianceResult.objects.select_related("project", "report", "analyzed_by").prefetch_related("rule_results")
        user = self.request.user
        if user.is_admin() or user.can_manage_projects():
            return queryset
        return queryset.filter(project__owner=user)

    @action(detail=False, methods=["post"], url_path="analyze-report")
    def analyze_report(self, request):
        report_id = request.data.get("report_id")
        if not report_id:
            return Response({"error": "report_id is required"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            report = Report.objects.select_related("project").get(id=report_id)
        except Report.DoesNotExist:
            return Response({"error": "Report not found"}, status=status.HTTP_404_NOT_FOUND)

        project = report.project
        project_score = int(project.compliance_score or 0)
        score = max(25, min(100, project_score if project_score else 72))
        if score >= 80:
            level = "Compliant"
        elif score >= 60:
            level = "Needs Review"
        elif score >= 45:
            level = "In Progress"
        else:
            level = "Critical"

        total_rules = 12
        rules_passed = max(1, round((score / 100) * total_rules))
        rules_failed = total_rules - rules_passed
        critical_failures = 2 if level == "Critical" else 1 if level == "Needs Review" else 0

        result = ComplianceResult.objects.create(
            project=project,
            report=report,
            parc_version=request.data.get("parc_version", "2023"),
            overall_score=score,
            compliance_level=level,
            total_rules_checked=total_rules,
            rules_passed=rules_passed,
            rules_failed=rules_failed,
            critical_failures=critical_failures,
            detailed_results={
                "source": "integrated_demo_analyzer",
                "status": level,
                "projectCode": project.project_code,
            },
            recommendations=project.key_findings or ["Review the latest project evidence package."],
            analyzed_by=request.user,
        )

        RuleResult.objects.create(
            compliance_result=result,
            rule_id="PARC-COMP-001",
            rule_description="Core project documentation completeness",
            passed=score >= 70,
            score=score,
            criticality="major" if score < 70 else "minor",
            evidence_found=report.submission_notes or "Generated from current report metadata.",
            failure_reason="Additional documentation is required." if score < 70 else "",
            recommendations="Upload updated supporting evidence and re-run analysis.",
        )

        report.status = "Analyzed"
        report.save(update_fields=["status", "updated_at"])

        serializer = self.get_serializer(result)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
