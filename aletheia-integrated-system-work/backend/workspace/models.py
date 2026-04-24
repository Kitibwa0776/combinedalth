from django.db import models
from core.models import TimestampedModel


class Notification(TimestampedModel):
    CATEGORY_CHOICES = [("alert", "Alert"), ("update", "Update"), ("team", "Team")]

    user = models.ForeignKey("authentication.User", on_delete=models.CASCADE, related_name="notifications")
    title = models.CharField(max_length=200)
    message = models.TextField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default="update")
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title


class UserPreference(TimestampedModel):
    user = models.OneToOneField("authentication.User", on_delete=models.CASCADE, related_name="preferences")
    notification_email = models.EmailField(blank=True, default="")
    default_review_mode = models.CharField(max_length=20, default="standard")
    enable_compliance_reminders = models.BooleanField(default=True)
    show_analytics_on_dashboard = models.BooleanField(default=True)
    require_manager_approval_before_export = models.BooleanField(default=False)

    def __str__(self):
        return f"Preferences for {self.user.email}"


class HelpArticle(TimestampedModel):
    title = models.CharField(max_length=200)
    body = models.TextField()
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ["title"]

    def __str__(self):
        return self.title
