from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import AnalyticsSummaryView, DashboardView, HelpArticleListView, NotificationViewSet, TeamListView, UserPreferenceView

router = DefaultRouter()
router.register(r"notifications", NotificationViewSet, basename="notification")

urlpatterns = [
    path("", include(router.urls)),
    path("settings/", UserPreferenceView.as_view(), name="settings"),
    path("help-articles/", HelpArticleListView.as_view(), name="help_articles"),
    path("team/", TeamListView.as_view(), name="team"),
    path("analytics/", AnalyticsSummaryView.as_view(), name="analytics"),
    path("dashboard/", DashboardView.as_view(), name="dashboard"),
]
