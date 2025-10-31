from rest_framework import serializers
from .models import AssistanceCategory, AssistanceRequest, Volunteer, AssistanceOffer, Donation


class AssistanceCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = AssistanceCategory
        fields = ['id', 'name', 'description', 'icon', 'color', 'is_active']


class AssistanceRequestSerializer(serializers.ModelSerializer):
    requester_name = serializers.CharField(source='requester.get_full_name', read_only=True)
    category_name = serializers.CharField(source='category.name', read_only=True)
    location_name = serializers.CharField(source='location.name', read_only=True)
    
    class Meta:
        model = AssistanceRequest
        fields = [
            'id', 'category', 'category_name', 'requester', 'requester_name',
            'title', 'description', 'location', 'location_name', 'address',
            'urgency', 'status', 'contact_phone', 'images', 'created_at', 'updated_at'
        ]


class VolunteerSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source='user.get_full_name', read_only=True)
    location_name = serializers.CharField(source='location.name', read_only=True)
    
    class Meta:
        model = Volunteer
        fields = [
            'id', 'user', 'user_name', 'phone', 'location', 'location_name',
            'skills', 'availability', 'is_active', 'created_at'
        ]


class AssistanceOfferSerializer(serializers.ModelSerializer):
    request_title = serializers.CharField(source='request.title', read_only=True)
    volunteer_name = serializers.CharField(source='volunteer.user.get_full_name', read_only=True)
    
    class Meta:
        model = AssistanceOffer
        fields = [
            'id', 'request', 'request_title', 'volunteer', 'volunteer_name',
            'message', 'status', 'created_at'
        ]


class DonationSerializer(serializers.ModelSerializer):
    donor_name = serializers.CharField(source='donor.get_full_name', read_only=True)
    location_name = serializers.CharField(source='location.name', read_only=True)
    
    class Meta:
        model = Donation
        fields = [
            'id', 'donor', 'donor_name', 'title', 'description', 'donation_type',
            'amount', 'location', 'location_name', 'contact_phone', 'is_available', 'created_at'
        ]
