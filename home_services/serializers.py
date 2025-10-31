from rest_framework import serializers
from .models import HomeService, ServiceProvider, Service, Appointment, HomeServiceReview


class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = ['id', 'name', 'description', 'price', 'duration', 'category', 'is_available']


class ServiceProviderSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceProvider
        fields = ['id', 'name', 'specialization', 'experience_years', 'phone', 'image', 'is_available']


class HomeServiceReviewSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source='user.get_full_name', read_only=True)
    
    class Meta:
        model = HomeServiceReview
        fields = ['id', 'user_name', 'rating', 'comment', 'created_at']


class HomeServiceSerializer(serializers.ModelSerializer):
    services = ServiceSerializer(many=True, read_only=True)
    providers = ServiceProviderSerializer(many=True, read_only=True)
    reviews = HomeServiceReviewSerializer(many=True, read_only=True)
    location_name = serializers.CharField(source='location.name', read_only=True)
    
    class Meta:
        model = HomeService
        fields = [
            'id', 'name', 'description', 'location', 'location_name',
            'phone', 'email', 'website', 'rating', 'review_count',
            'service_type', 'services_offered', 'working_hours',
            'price_range', 'accepts_appointments', 'emergency_available',
            'image', 'is_active', 'created_at', 'services', 'providers', 'reviews'
        ]


class AppointmentSerializer(serializers.ModelSerializer):
    home_service_name = serializers.CharField(source='home_service.name', read_only=True)
    service_provider_name = serializers.CharField(source='service_provider.name', read_only=True)
    service_name = serializers.CharField(source='service.name', read_only=True)
    
    class Meta:
        model = Appointment
        fields = [
            'id', 'home_service', 'home_service_name', 'service_provider', 'service_provider_name',
            'service', 'service_name', 'customer_name', 'customer_phone', 'address',
            'appointment_date', 'appointment_time', 'status', 'notes', 'created_at'
        ]
