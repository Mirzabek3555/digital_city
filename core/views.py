from django.shortcuts import render
from django.http import JsonResponse
from django.views.generic import TemplateView
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import ServiceCategory, Location
from .serializers import ServiceCategorySerializer, LocationSerializer


class HomeView(TemplateView):
    """Asosiy sahifa"""
    template_name = 'core/home.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = ServiceCategory.objects.filter(is_active=True)
        return context


class ServiceCategoryViewSet(viewsets.ReadOnlyModelViewSet):
    """Xizmat kategoriyalari API"""
    queryset = ServiceCategory.objects.filter(is_active=True)
    serializer_class = ServiceCategorySerializer


class LocationViewSet(viewsets.ReadOnlyModelViewSet):
    """Joylashuvlar API"""
    queryset = Location.objects.all()
    serializer_class = LocationSerializer
    
    @action(detail=False, methods=['get'])
    def nearby(self, request):
        """Yaqin joylashuvlarni topish"""
        lat = request.query_params.get('lat')
        lng = request.query_params.get('lng')
        radius = request.query_params.get('radius', 10)  # km
        
        if not lat or not lng:
            return Response({'error': 'Latitude va longitude kerak'}, status=400)
        
        # Bu yerda geolocation hisoblash logikasi bo'ladi
        # Hozircha barcha joylashuvlarni qaytaramiz
        locations = self.get_queryset()
        serializer = self.get_serializer(locations, many=True)
        return Response(serializer.data)


def api_status(request):
    """API holati"""
    return JsonResponse({
        'status': 'active',
        'message': 'Raqamli Tuproqqal\'a API ishlamoqda',
        'version': '1.0.0'
    })
