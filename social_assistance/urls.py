from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'categories', views.AssistanceCategoryViewSet)
router.register(r'requests', views.AssistanceRequestViewSet)
router.register(r'volunteers', views.VolunteerViewSet)
router.register(r'offers', views.AssistanceOfferViewSet)
router.register(r'donations', views.DonationViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
