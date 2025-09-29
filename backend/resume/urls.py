from django.urls import path, include
from rest_framework_nested import routers

from . import views

router = routers.DefaultRouter()
router.register(r"skills", views.SkillViewSet)

urlpatterns = [
    path("", include(router.urls)),
]
