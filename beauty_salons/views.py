from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import BeautySalon, Service, Master, Appointment, BeautySalonReview
from .serializers import (
    BeautySalonSerializer, ServiceSerializer, MasterSerializer,
    AppointmentSerializer, BeautySalonReviewSerializer
)


class BeautySalonViewSet(viewsets.ReadOnlyModelViewSet):
    """Go'zallik salonlari API"""
    queryset = BeautySalon.objects.filter(is_active=True)
    serializer_class = BeautySalonSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['salon_type', 'price_range', 'accepts_appointments']
    search_fields = ['name', 'description', 'services_offered']
    ordering_fields = ['rating', 'created_at', 'name']
    ordering = ['-rating']
    
    @action(detail=True, methods=['get'])
    def services(self, request, pk=None):
        """Salon xizmatlarini olish"""
        salon = self.get_object()
        services = salon.services.filter(is_available=True)
        serializer = ServiceSerializer(services, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['get'])
    def masters(self, request, pk=None):
        """Salon ustalarini olish"""
        salon = self.get_object()
        masters = salon.masters.filter(is_available=True)
        serializer = MasterSerializer(masters, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def add_review(self, request, pk=None):
        """Salonga sharh qo'shish"""
        salon = self.get_object()
        serializer = BeautySalonReviewSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(salon=salon, user=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ServiceViewSet(viewsets.ReadOnlyModelViewSet):
    """Xizmatlar API"""
    queryset = Service.objects.filter(is_available=True)
    serializer_class = ServiceSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ['salon', 'category', 'is_available']
    search_fields = ['name', 'description']


class MasterViewSet(viewsets.ReadOnlyModelViewSet):
    """Ustalar API"""
    queryset = Master.objects.filter(is_available=True)
    serializer_class = MasterSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ['salon', 'specialization']
    search_fields = ['name', 'specialization']


class AppointmentViewSet(viewsets.ModelViewSet):
    """Navbatlar API"""
    serializer_class = AppointmentSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['salon', 'master', 'status', 'customer_phone']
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
