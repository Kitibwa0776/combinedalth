import uuid
from django.db import models
from core.models import TimestampedModel


class Project(TimestampedModel):
    STATUS_CHOICES = [
        ("Compliant", "Compliant"),
        ("Needs Review", "Needs Review"),
        ("In Progress", "In Progress"),
        ("Critical", "Critical"),
    ]
    RISK_CHOICES = [("Low", "Low"), ("Medium", "Medium"), ("High", "High")]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    project_code = models.CharField(max_length=50, unique=True, db_index=True)
    name = models.CharField(max_length=200, db_index=True)
    company = models.CharField(max_length=120, blank=True, default="")
    location = models.CharField(max_length=255, blank=True, default="")
    phase = models.CharField(max_length=100, blank=True, default="")
    mineral_type = models.CharField(max_length=100, blank=True, default="")
    description = models.TextField(blank=True, default="")
    summary = models.TextField(blank=True, default="")
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default="In Progress", db_index=True)
    risk_level = models.CharField(max_length=20, choices=RISK_CHOICES, default="Medium")
    compliance_score = models.PositiveIntegerField(default=0)
    pending_actions = models.PositiveIntegerField(default=0)
    key_findings = models.JSONField(default=list, blank=True)
    metadata = models.JSONField(default=dict, blank=True)
    owner = models.ForeignKey("authentication.User", on_delete=models.CASCADE, related_name="projects")

    class Meta:
        ordering = ["-updated_at", "name"]

    def __str__(self):
        return f"{self.project_code} - {self.name}"

    @property
    def report_count(self):
        return self.reports.count()

    @property
    def owner_name(self):
        return self.owner.full_name or self.owner.email
