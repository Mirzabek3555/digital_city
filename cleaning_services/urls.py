from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'services', views.CleaningServiceViewSet)
router.register(r'cleaners', views.CleanerViewSet)
router.register(r'service-items', views.ServiceViewSet)
router.register(r'appointments', views.AppointmentViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
