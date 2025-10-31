from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import AssistanceCategory, AssistanceRequest, Volunteer, AssistanceOffer, Donation
from .serializers import (
    AssistanceCategorySerializer, AssistanceRequestSerializer, VolunteerSerializer,
    AssistanceOfferSerializer, DonationSerializer
)


class AssistanceCategoryViewSet(viewsets.ReadOnlyModelViewSet):
    """Yordam kategoriyalari API"""
    queryset = AssistanceCategory.objects.filter(is_active=True)
    serializer_class = AssistanceCategorySerializer


class AssistanceRequestViewSet(viewsets.ModelViewSet):
    """Yordam so'rovlari API"""
    queryset = AssistanceRequest.objects.all()
    serializer_class = AssistanceRequestSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['category', 'urgency', 'status']
    search_fields = ['title', 'description']
    ordering_fields = ['created_at', 'urgency']
    ordering = ['-created_at']


class VolunteerViewSet(viewsets.ModelViewSet):
    """Volontyorlar API"""
    queryset = Volunteer.objects.filter(is_active=True)
    serializer_class = VolunteerSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ['location', 'skills']
    search_fields = ['user__first_name', 'user__last_name', 'skills']


class AssistanceOfferViewSet(viewsets.ModelViewSet):
    """Yordam takliflari API"""
    queryset = AssistanceOffer.objects.all()
    serializer_class = AssistanceOfferSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['request', 'volunteer', 'status']


class DonationViewSet(viewsets.ModelViewSet):
    """Xayriyalar API"""
    queryset = Donation.objects.filter(is_available=True)
    serializer_class = DonationSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['donation_type', 'location']
    search_fields = ['title', 'description']
    ordering_fields = ['created_at']
    ordering = ['-created_at']
