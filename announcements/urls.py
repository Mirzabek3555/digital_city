from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'categories', views.AnnouncementCategoryViewSet)
router.register(r'announcements', views.AnnouncementViewSet)
router.register(r'favorites', views.AnnouncementFavoriteViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
