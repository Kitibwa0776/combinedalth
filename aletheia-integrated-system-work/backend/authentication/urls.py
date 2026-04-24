from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView

from .views import (
    CustomTokenObtainPairView,
    PasswordChangeView,
    PasswordResetRequestView,
    RegisterView,
    UserListView,
    UserProfileView,
    logout_view,
)

urlpatterns = [
    path("register/", RegisterView.as_view(), name="register"),
    path("login/", CustomTokenObtainPairView.as_view(), name="login"),
    path("token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("logout/", logout_view, name="logout"),
    path("profile/", UserProfileView.as_view(), name="profile"),
    path("users/", UserListView.as_view(), name="user_list"),
    path("password/change/", PasswordChangeView.as_view(), name="password_change"),
    path("password/reset-request/", PasswordResetRequestView.as_view(), name="password_reset_request"),
]
