from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import AnnouncementCategory, Announcement, AnnouncementView, AnnouncementFavorite
from .serializers import (
    AnnouncementCategorySerializer, AnnouncementSerializer,
    AnnouncementViewSerializer, AnnouncementFavoriteSerializer
)


class AnnouncementCategoryViewSet(viewsets.ReadOnlyModelViewSet):
    """E'lon kategoriyalari API"""
    queryset = AnnouncementCategory.objects.filter(is_active=True)
    serializer_class = AnnouncementCategorySerializer


class AnnouncementViewSet(viewsets.ModelViewSet):
    """E'lonlar API"""
    queryset = Announcement.objects.filter(status='approved')
    serializer_class = AnnouncementSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['category', 'announcement_type', 'location', 'is_featured']
    search_fields = ['title', 'description', 'address']
    ordering_fields = ['created_at', 'views_count', 'price']
    ordering = ['-created_at']
    
    @action(detail=True, methods=['post'])
    def view(self, request, pk=None):
        """E'loni ko'rish"""
        announcement = self.get_object()
        ip_address = request.META.get('REMOTE_ADDR')
        
        # Ko'rish sonini oshirish
        announcement.views_count += 1
        announcement.save()
        
        # Ko'rish yozuvini yaratish
        AnnouncementView.objects.get_or_create(
            announcement=announcement,
            ip_address=ip_address,
            user=request.user if request.user.is_authenticated else None
        )
        
        return Response({'status': 'viewed'})
    
    @action(detail=True, methods=['post'])
    def favorite(self, request, pk=None):
        """E'loni sevimlilarga qo'shish"""
        announcement = self.get_object()
        favorite, created = AnnouncementFavorite.objects.get_or_create(
            announcement=announcement,
            user=request.user
        )
        
        if created:
            return Response({'status': 'added_to_favorites'})
        else:
            favorite.delete()
            return Response({'status': 'removed_from_favorites'})


class AnnouncementFavoriteViewSet(viewsets.ReadOnlyModelViewSet):
    """Sevimli e'lonlar API"""
    serializer_class = AnnouncementFavoriteSerializer
    queryset = AnnouncementFavorite.objects.none()
    
    def get_queryset(self):
        if self.request.user.is_authenticated:
            return AnnouncementFavorite.objects.filter(user=self.request.user)
        return AnnouncementFavorite.objects.none()
