from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import HomeService, ServiceProvider, Service, Appointment, HomeServiceReview
from .serializers import (
    HomeServiceSerializer, ServiceSerializer, ServiceProviderSerializer,
    AppointmentSerializer, HomeServiceReviewSerializer
)


class HomeServiceViewSet(viewsets.ReadOnlyModelViewSet):
    """Uyga chaqirish xizmatlari API"""
    queryset = HomeService.objects.filter(is_active=True)
    serializer_class = HomeServiceSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['service_type', 'price_range', 'accepts_appointments', 'emergency_available']
    search_fields = ['name', 'description', 'services_offered']
    ordering_fields = ['rating', 'created_at', 'name']
    ordering = ['-rating']
    
    @action(detail=True, methods=['get'])
    def services(self, request, pk=None):
        """Xizmatlar ro'yxatini olish"""
        home_service = self.get_object()
        services = home_service.services.filter(is_available=True)
        serializer = ServiceSerializer(services, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['get'])
    def providers(self, request, pk=None):
        """Xizmat ko'rsatuvchilar ro'yxatini olish"""
        home_service = self.get_object()
        providers = home_service.providers.filter(is_available=True)
        serializer = ServiceProviderSerializer(providers, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def add_review(self, request, pk=None):
        """Xizmatga sharh qo'shish"""
        home_service = self.get_object()
        serializer = HomeServiceReviewSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(home_service=home_service, user=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ServiceViewSet(viewsets.ReadOnlyModelViewSet):
    """Xizmatlar API"""
    queryset = Service.objects.filter(is_available=True)
    serializer_class = ServiceSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ['home_service', 'category', 'is_available']
    search_fields = ['name', 'description']


class ServiceProviderViewSet(viewsets.ReadOnlyModelViewSet):
    """Xizmat ko'rsatuvchilar API"""
    queryset = ServiceProvider.objects.filter(is_available=True)
    serializer_class = ServiceProviderSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ['home_service', 'specialization']
    search_fields = ['name', 'specialization']


class AppointmentViewSet(viewsets.ModelViewSet):
    """Navbatlar API"""
    serializer_class = AppointmentSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['home_service', 'service_provider', 'status', 'customer_phone']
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
