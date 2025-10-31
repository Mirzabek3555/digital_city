from rest_framework import serializers
from .models import AnnouncementCategory, Announcement, AnnouncementView, AnnouncementFavorite


class AnnouncementCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = AnnouncementCategory
        fields = ['id', 'name', 'description', 'icon', 'color', 'is_active']


class AnnouncementSerializer(serializers.ModelSerializer):
    author_name = serializers.CharField(source='author.get_full_name', read_only=True)
    category_name = serializers.CharField(source='category.name', read_only=True)
    location_name = serializers.CharField(source='location.name', read_only=True)
    
    class Meta:
        model = Announcement
        fields = [
            'id', 'category', 'category_name', 'author', 'author_name',
            'title', 'description', 'announcement_type', 'location', 'location_name',
            'address', 'price', 'contact_phone', 'contact_email', 'images',
            'status', 'is_featured', 'views_count', 'expires_at', 'created_at', 'updated_at'
        ]


class AnnouncementViewSerializer(serializers.ModelSerializer):
    class Meta:
        model = AnnouncementView
        fields = ['id', 'announcement', 'user', 'ip_address', 'viewed_at']


class AnnouncementFavoriteSerializer(serializers.ModelSerializer):
    announcement_title = serializers.CharField(source='announcement.title', read_only=True)
    
    class Meta:
        model = AnnouncementFavorite
        fields = ['id', 'announcement', 'announcement_title', 'created_at']
