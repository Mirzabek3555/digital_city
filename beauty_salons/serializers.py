from rest_framework import serializers
from .models import BeautySalon, Service, Master, Appointment, BeautySalonReview


class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = ['id', 'name', 'description', 'price', 'duration', 'category', 'is_available']


class MasterSerializer(serializers.ModelSerializer):
    class Meta:
        model = Master
        fields = ['id', 'name', 'specialization', 'experience_years', 'phone', 'image', 'is_available']


class BeautySalonReviewSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source='user.get_full_name', read_only=True)
    
    class Meta:
        model = BeautySalonReview
        fields = ['id', 'user_name', 'rating', 'comment', 'created_at']


class BeautySalonSerializer(serializers.ModelSerializer):
    services = ServiceSerializer(many=True, read_only=True)
    masters = MasterSerializer(many=True, read_only=True)
    reviews = BeautySalonReviewSerializer(many=True, read_only=True)
    location_name = serializers.CharField(source='location.name', read_only=True)
    
    class Meta:
        model = BeautySalon
        fields = [
            'id', 'name', 'description', 'location', 'location_name',
            'phone', 'email', 'website', 'rating', 'review_count',
            'salon_type', 'services_offered', 'working_hours',
            'price_range', 'accepts_appointments', 'image', 'is_active',
            'created_at', 'services', 'masters', 'reviews'
        ]


class AppointmentSerializer(serializers.ModelSerializer):
    salon_name = serializers.CharField(source='salon.name', read_only=True)
    master_name = serializers.CharField(source='master.name', read_only=True)
    service_name = serializers.CharField(source='service.name', read_only=True)
    
    class Meta:
        model = Appointment
        fields = [
            'id', 'salon', 'salon_name', 'master', 'master_name',
            'service', 'service_name', 'customer_name', 'customer_phone',
            'appointment_date', 'appointment_time', 'status', 'notes', 'created_at'
        ]
