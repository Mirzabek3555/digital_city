from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'salons', views.BeautySalonViewSet)
router.register(r'services', views.ServiceViewSet)
router.register(r'masters', views.MasterViewSet)
router.register(r'appointments', views.AppointmentViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
