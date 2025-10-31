from rest_framework import serializers
from .models import MedicalClinic, Doctor, Service, Appointment, MedicalClinicReview


class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = ['id', 'name', 'description', 'price', 'duration', 'category', 'is_available']


class DoctorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Doctor
        fields = ['id', 'name', 'specialization', 'experience_years', 'education', 'phone', 'image', 'is_available']


class MedicalClinicReviewSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source='user.get_full_name', read_only=True)
    
    class Meta:
        model = MedicalClinicReview
        fields = ['id', 'user_name', 'rating', 'comment', 'created_at']


class MedicalClinicSerializer(serializers.ModelSerializer):
    services = ServiceSerializer(many=True, read_only=True)
    doctors = DoctorSerializer(many=True, read_only=True)
    reviews = MedicalClinicReviewSerializer(many=True, read_only=True)
    location_name = serializers.CharField(source='location.name', read_only=True)
    
    class Meta:
        model = MedicalClinic
        fields = [
            'id', 'name', 'description', 'location', 'location_name',
            'phone', 'email', 'website', 'rating', 'review_count',
            'clinic_type', 'specialties', 'working_hours',
            'accepts_insurance', 'emergency_available', 'image', 'is_active',
            'created_at', 'services', 'doctors', 'reviews'
        ]


class AppointmentSerializer(serializers.ModelSerializer):
    clinic_name = serializers.CharField(source='clinic.name', read_only=True)
    doctor_name = serializers.CharField(source='doctor.name', read_only=True)
    service_name = serializers.CharField(source='service.name', read_only=True)
    
    class Meta:
        model = Appointment
        fields = [
            'id', 'clinic', 'clinic_name', 'doctor', 'doctor_name',
            'service', 'service_name', 'patient_name', 'patient_phone',
            'appointment_date', 'appointment_time', 'status', 'notes', 'created_at'
        ]
