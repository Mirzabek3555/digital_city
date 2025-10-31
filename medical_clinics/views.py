from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import MedicalClinic, Doctor, Service, Appointment, MedicalClinicReview
from .serializers import (
    MedicalClinicSerializer, ServiceSerializer, DoctorSerializer,
    AppointmentSerializer, MedicalClinicReviewSerializer
)


class MedicalClinicViewSet(viewsets.ReadOnlyModelViewSet):
    """Tibbiy klinikalar API"""
    queryset = MedicalClinic.objects.filter(is_active=True)
    serializer_class = MedicalClinicSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['clinic_type', 'accepts_insurance', 'emergency_available']
    search_fields = ['name', 'description', 'specialties']
    ordering_fields = ['rating', 'created_at', 'name']
    ordering = ['-rating']
    
    @action(detail=True, methods=['get'])
    def services(self, request, pk=None):
        """Klinika xizmatlarini olish"""
        clinic = self.get_object()
        services = clinic.services.filter(is_available=True)
        serializer = ServiceSerializer(services, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['get'])
    def doctors(self, request, pk=None):
        """Klinika shifokorlarini olish"""
        clinic = self.get_object()
        doctors = clinic.doctors.filter(is_available=True)
        serializer = DoctorSerializer(doctors, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def add_review(self, request, pk=None):
        """Klinikaga sharh qo'shish"""
        clinic = self.get_object()
        serializer = MedicalClinicReviewSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(clinic=clinic, user=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ServiceViewSet(viewsets.ReadOnlyModelViewSet):
    """Xizmatlar API"""
    queryset = Service.objects.filter(is_available=True)
    serializer_class = ServiceSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ['clinic', 'category', 'is_available']
    search_fields = ['name', 'description']


class DoctorViewSet(viewsets.ReadOnlyModelViewSet):
    """Shifokorlar API"""
    queryset = Doctor.objects.filter(is_available=True)
    serializer_class = DoctorSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ['clinic', 'specialization']
    search_fields = ['name', 'specialization']


class AppointmentViewSet(viewsets.ModelViewSet):
    """Navbatlar API"""
    serializer_class = AppointmentSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['clinic', 'doctor', 'status', 'patient_phone']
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
