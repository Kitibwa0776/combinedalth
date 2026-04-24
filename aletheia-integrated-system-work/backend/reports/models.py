import os
import uuid
from django.core.validators import FileExtensionValidator
from django.db import models
from core.models import TimestampedModel


def report_upload_path(instance, filename):
    code = instance.project.project_code if instance.project else "unassigned"
    return f"reports/{code}/{filename}"


class Report(TimestampedModel):
    STATUS_CHOICES = [
        ("Uploaded", "Uploaded"),
        ("Processing", "Processing"),
        ("Analyzed", "Analyzed"),
        ("Failed", "Failed"),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    project = models.ForeignKey("projects.Project", on_delete=models.CASCADE, related_name="reports")
    title = models.CharField(max_length=255, db_index=True)
    document_type = models.CharField(max_length=120, blank=True, default="")
    submission_notes = models.TextField(blank=True, default="")
    reviewer = models.ForeignKey(
        "authentication.User",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="assigned_reports",
    )
    due_date = models.DateField(null=True, blank=True)
    file = models.FileField(
        upload_to=report_upload_path,
        null=True,
        blank=True,
        validators=[FileExtensionValidator(allowed_extensions=["pdf", "doc", "docx", "xlsx", "xls", "png", "jpg", "jpeg"])],
    )
    filename = models.CharField(max_length=255, blank=True, default="")
    file_size = models.BigIntegerField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Uploaded")
    uploaded_by = models.ForeignKey(
        "authentication.User",
        on_delete=models.SET_NULL,
        null=True,
        related_name="uploaded_reports",
    )
    metadata = models.JSONField(default=dict, blank=True)

    class Meta:
        ordering = ["-created_at"]

    def save(self, *args, **kwargs):
        if self.file:
            self.filename = self.filename or os.path.basename(self.file.name)
            self.file_size = self.file.size
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title
