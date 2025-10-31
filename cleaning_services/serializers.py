from rest_framework import serializers
from .models import CleaningService, Cleaner, Service, Appointment, CleaningServiceReview


class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = ['id', 'name', 'description', 'price', 'duration', 'category', 'is_available']


class CleanerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cleaner
        fields = ['id', 'name', 'phone', 'experience_years', 'specialization', 'image', 'is_available']


class CleaningServiceReviewSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source='user.get_full_name', read_only=True)
    
    class Meta:
        model = CleaningServiceReview
        fields = ['id', 'user_name', 'rating', 'comment', 'created_at']


class CleaningServiceSerializer(serializers.ModelSerializer):
    services = ServiceSerializer(many=True, read_only=True)
    cleaners = CleanerSerializer(many=True, read_only=True)
    reviews = CleaningServiceReviewSerializer(many=True, read_only=True)
    location_name = serializers.CharField(source='location.name', read_only=True)
    
    class Meta:
        model = CleaningService
        fields = [
            'id', 'name', 'description', 'location', 'location_name',
            'phone', 'email', 'website', 'rating', 'review_count',
            'service_type', 'services_offered', 'working_hours',
            'price_per_hour', 'min_duration', 'equipment_provided',
            'eco_friendly', 'image', 'is_active', 'created_at',
            'services', 'cleaners', 'reviews'
        ]


class AppointmentSerializer(serializers.ModelSerializer):
    cleaning_service_name = serializers.CharField(source='cleaning_service.name', read_only=True)
    cleaner_name = serializers.CharField(source='cleaner.name', read_only=True)
    service_name = serializers.CharField(source='service.name', read_only=True)
    
    class Meta:
        model = Appointment
        fields = [
            'id', 'cleaning_service', 'cleaning_service_name', 'cleaner', 'cleaner_name',
            'service', 'service_name', 'customer_name', 'customer_phone', 'address',
            'appointment_date', 'appointment_time', 'duration', 'status', 'notes', 'created_at'
        ]
