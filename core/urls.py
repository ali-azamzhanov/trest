from django.urls import path, include
from rest_framework import routers
from .views import (
    RegisterView, CustomTokenObtainPairView, LogoutView,
    ProfileView, ChangePasswordView, PostViewSet
)
from rest_framework_simplejwt.views import TokenRefreshView
from .views import CustomTokenRefreshView

router = routers.DefaultRouter()
router.register(r"posts", PostViewSet, basename="post")

urlpatterns = [
    path("register/", RegisterView.as_view(), name="register"),
    path("token/", CustomTokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("token/refresh/", CustomTokenRefreshView.as_view(), name="token_refresh"),
    path("logout/", LogoutView.as_view(), name="logout"),
    path("profile/", ProfileView.as_view(), name="profile"),
    path("change-password/", ChangePasswordView.as_view(), name="change_password"),
    path("", include(router.urls)),
    # backward-compatible prefix so requests to /get/posts/ also work
    path("get/", include(router.urls)),
]
