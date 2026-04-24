import uuid
from django.db import models
from core.models import TimestampedModel


class ComplianceResult(TimestampedModel):
    LEVEL_CHOICES = [
        ("Compliant", "Compliant"),
        ("Needs Review", "Needs Review"),
        ("In Progress", "In Progress"),
        ("Critical", "Critical"),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    project = models.ForeignKey("projects.Project", on_delete=models.CASCADE, related_name="compliance_results")
    report = models.ForeignKey("reports.Report", on_delete=models.CASCADE, related_name="compliance_results")
    parc_version = models.CharField(max_length=10, default="2023", db_index=True)
    overall_score = models.FloatField(default=0.0)
    compliance_level = models.CharField(max_length=30, choices=LEVEL_CHOICES, default="In Progress")
    total_rules_checked = models.PositiveIntegerField(default=0)
    rules_passed = models.PositiveIntegerField(default=0)
    rules_failed = models.PositiveIntegerField(default=0)
    critical_failures = models.PositiveIntegerField(default=0)
    detailed_results = models.JSONField(default=dict, blank=True)
    recommendations = models.JSONField(default=list, blank=True)
    analyzed_by = models.ForeignKey("authentication.User", on_delete=models.SET_NULL, null=True, related_name="compliance_checks")

    class Meta:
        ordering = ["-created_at"]

    @property
    def pass_rate(self):
        return 0 if self.total_rules_checked == 0 else round((self.rules_passed / self.total_rules_checked) * 100, 1)

    def __str__(self):
        return f"{self.project.name} - {self.compliance_level}"


class RuleResult(TimestampedModel):
    CRITICALITY_CHOICES = [("critical", "Critical"), ("major", "Major"), ("minor", "Minor")]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    compliance_result = models.ForeignKey(ComplianceResult, on_delete=models.CASCADE, related_name="rule_results")
    rule_id = models.CharField(max_length=50, db_index=True)
    rule_description = models.TextField()
    passed = models.BooleanField(default=False, db_index=True)
    score = models.FloatField(default=0.0)
    criticality = models.CharField(max_length=20, choices=CRITICALITY_CHOICES, default="minor")
    evidence_found = models.TextField(blank=True, default="")
    failure_reason = models.TextField(blank=True, default="")
    recommendations = models.TextField(blank=True, default="")

    class Meta:
        ordering = ["rule_id"]

    def __str__(self):
        return f"{self.rule_id}: {'PASS' if self.passed else 'FAIL'}"
