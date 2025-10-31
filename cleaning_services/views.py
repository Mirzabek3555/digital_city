from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import CleaningService, Cleaner, Service, Appointment, CleaningServiceReview
from .serializers import (
    CleaningServiceSerializer, ServiceSerializer, CleanerSerializer,
    AppointmentSerializer, CleaningServiceReviewSerializer
)


class CleaningServiceViewSet(viewsets.ReadOnlyModelViewSet):
    """Tozalash xizmatlari API"""
    queryset = CleaningService.objects.filter(is_active=True)
    serializer_class = CleaningServiceSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['service_type', 'equipment_provided', 'eco_friendly']
    search_fields = ['name', 'description', 'services_offered']
    ordering_fields = ['rating', 'created_at', 'name']
    ordering = ['-rating']
    
    @action(detail=True, methods=['get'])
    def services(self, request, pk=None):
        """Xizmatlar ro'yxatini olish"""
        cleaning_service = self.get_object()
        services = cleaning_service.services.filter(is_available=True)
        serializer = ServiceSerializer(services, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['get'])
    def cleaners(self, request, pk=None):
        """Tozalovchilar ro'yxatini olish"""
        cleaning_service = self.get_object()
        cleaners = cleaning_service.cleaners.filter(is_available=True)
        serializer = CleanerSerializer(cleaners, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def add_review(self, request, pk=None):
        """Tozalash xizmatiga sharh qo'shish"""
        cleaning_service = self.get_object()
        serializer = CleaningServiceReviewSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(cleaning_service=cleaning_service, user=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ServiceViewSet(viewsets.ReadOnlyModelViewSet):
    """Xizmatlar API"""
    queryset = Service.objects.filter(is_available=True)
    serializer_class = ServiceSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ['cleaning_service', 'category', 'is_available']
    search_fields = ['name', 'description']


class CleanerViewSet(viewsets.ReadOnlyModelViewSet):
    """Tozalovchilar API"""
    queryset = Cleaner.objects.filter(is_available=True)
    serializer_class = CleanerSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ['cleaning_service', 'specialization']
    search_fields = ['name', 'specialization']


class AppointmentViewSet(viewsets.ModelViewSet):
    """Navbatlar API"""
    serializer_class = AppointmentSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['cleaning_service', 'cleaner', 'status', 'customer_phone']
    queryset = Appointment.objects.none()
    
    def get_queryset(self):
        if self.request.user.is_staff:
            return Appointment.objects.all()
        return Appointment.objects.none()
    
    def perform_create(self, serializer):
        serializer.save()
    
    @action(detail=True, methods=['post'])
    def update_status(self, request, pk=None):
        """Navbat holatini yangilash"""
        appointment = self.get_object()
        new_status = request.data.get('status')
        if new_status in [choice[0] for choice in Appointment.STATUS_CHOICES]:
            appointment.status = new_status
            appointment.save()
            return Response({'status': 'updated'})
        return Response({'error': 'Noto\'g\'ri holat'}, status=status.HTTP_400_BAD_REQUEST)
