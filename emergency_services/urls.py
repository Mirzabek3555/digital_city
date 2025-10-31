from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'services', views.EmergencyServiceViewSet)
router.register(r'calls', views.EmergencyCallViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
