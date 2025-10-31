from rest_framework import serializers
from .models import EmergencyService, EmergencyCall


class EmergencyServiceSerializer(serializers.ModelSerializer):
    location_name = serializers.CharField(source='location.name', read_only=True)
    
    class Meta:
        model = EmergencyService
        fields = [
            'id', 'name', 'service_type', 'phone_number', 'location', 'location_name',
            'description', 'is_active', 'created_at'
        ]


class EmergencyCallSerializer(serializers.ModelSerializer):
    emergency_service_name = serializers.CharField(source='emergency_service.name', read_only=True)
    
    class Meta:
        model = EmergencyCall
        fields = [
            'id', 'emergency_service', 'emergency_service_name', 'caller_name',
            'caller_phone', 'location', 'description', 'status', 'created_at', 'updated_at'
        ]
