from rest_framework import serializers
from .models import TransportService, Driver, Ride, TransportServiceReview


class DriverSerializer(serializers.ModelSerializer):
    class Meta:
        model = Driver
        fields = ['id', 'name', 'phone', 'license_number', 'experience_years', 'vehicle_type', 'vehicle_number', 'image', 'is_available']


class TransportServiceReviewSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source='user.get_full_name', read_only=True)
    
    class Meta:
        model = TransportServiceReview
        fields = ['id', 'user_name', 'rating', 'comment', 'created_at']


class TransportServiceSerializer(serializers.ModelSerializer):
    drivers = DriverSerializer(many=True, read_only=True)
    reviews = TransportServiceReviewSerializer(many=True, read_only=True)
    location_name = serializers.CharField(source='location.name', read_only=True)
    
    class Meta:
        model = TransportService
        fields = [
            'id', 'name', 'description', 'location', 'location_name',
            'phone', 'email', 'website', 'rating', 'review_count',
            'service_type', 'vehicle_types', 'working_hours',
            'price_per_km', 'min_fare', 'accepts_online_payment',
            'emergency_available', 'image', 'is_active', 'created_at',
            'drivers', 'reviews'
        ]


class RideSerializer(serializers.ModelSerializer):
    transport_service_name = serializers.CharField(source='transport_service.name', read_only=True)
    driver_name = serializers.CharField(source='driver.name', read_only=True)
    
    class Meta:
        model = Ride
        fields = [
            'id', 'transport_service', 'transport_service_name', 'driver', 'driver_name',
            'customer_name', 'customer_phone', 'pickup_address', 'destination_address',
            'pickup_time', 'estimated_duration', 'distance', 'fare', 'status',
            'notes', 'created_at'
        ]
