from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'services', views.HomeServiceViewSet)
router.register(r'providers', views.ServiceProviderViewSet)
router.register(r'service-items', views.ServiceViewSet)
router.register(r'appointments', views.AppointmentViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
