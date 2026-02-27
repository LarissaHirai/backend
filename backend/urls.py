
from django.contrib import admin
from django.urls import include, path
from rest_framework import routers
from core.views import ListViewSet, ItemViewSet

from .views import UserViewSet, GroupViewSet

router = routers.DefaultRouter()
router.register(r"users", UserViewSet)
router.register(r"groups", GroupViewSet)
router.register(r"list", ListViewSet, basename="list")
router.register(r"item", ItemViewSet, basename="item")

urlpatterns = [
    path("", include(router.urls)),
    path('admin/', admin.site.urls),
]
