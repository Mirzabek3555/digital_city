from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'services', views.TransportServiceViewSet)
router.register(r'drivers', views.DriverViewSet)
router.register(r'rides', views.RideViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
