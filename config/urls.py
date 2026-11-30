from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from tasks.views import RegisterView, TaskViewSet


router = DefaultRouter()
router.register('tasks', TaskViewSet, basename='tasks')


urlpatterns = [
    path('admin/', admin.site.urls),

    # User Registration
    path('api/register/', RegisterView.as_view()),

    # JWT Login
    path('api/login/', TokenObtainPairView.as_view()),

    # Refresh Token
    path('api/token/refresh/', TokenRefreshView.as_view()),

    # Task CRUD APIs
    path('api/', include(router.urls)),
]