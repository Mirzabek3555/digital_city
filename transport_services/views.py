from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import TransportService, Driver, Ride, TransportServiceReview
from .serializers import (
    TransportServiceSerializer, DriverSerializer, RideSerializer, TransportServiceReviewSerializer
)


class TransportServiceViewSet(viewsets.ReadOnlyModelViewSet):
    """Transport xizmatlari API"""
    queryset = TransportService.objects.filter(is_active=True)
    serializer_class = TransportServiceSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['service_type', 'accepts_online_payment', 'emergency_available']
    search_fields = ['name', 'description', 'vehicle_types']
    ordering_fields = ['rating', 'created_at', 'name']
    ordering = ['-rating']
    
    @action(detail=True, methods=['get'])
    def drivers(self, request, pk=None):
        """Haydovchilar ro'yxatini olish"""
        transport_service = self.get_object()
        drivers = transport_service.drivers.filter(is_available=True)
        serializer = DriverSerializer(drivers, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def add_review(self, request, pk=None):
        """Transport xizmatiga sharh qo'shish"""
        transport_service = self.get_object()
        serializer = TransportServiceReviewSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(transport_service=transport_service, user=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class DriverViewSet(viewsets.ReadOnlyModelViewSet):
    """Haydovchilar API"""
    queryset = Driver.objects.filter(is_available=True)
    serializer_class = DriverSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ['transport_service', 'vehicle_type']
    search_fields = ['name', 'vehicle_type']


class RideViewSet(viewsets.ModelViewSet):
    """Sayohatlar API"""
    serializer_class = RideSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['transport_service', 'driver', 'status', 'customer_phone']
    queryset = Ride.objects.none()
    
    def get_queryset(self):
        if self.request.user.is_staff:
            return Ride.objects.all()
        return Ride.objects.none()
    
    def perform_create(self, serializer):
        serializer.save()
    
    @action(detail=True, methods=['post'])
    def update_status(self, request, pk=None):
        """Sayohat holatini yangilash"""
        ride = self.get_object()
        new_status = request.data.get('status')
        if new_status in [choice[0] for choice in Ride.STATUS_CHOICES]:
            ride.status = new_status
            ride.save()
            return Response({'status': 'updated'})
        return Response({'error': 'Noto\'g\'ri holat'}, status=status.HTTP_400_BAD_REQUEST)
