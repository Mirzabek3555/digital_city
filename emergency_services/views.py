from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import EmergencyService, EmergencyCall
from .serializers import EmergencyServiceSerializer, EmergencyCallSerializer


class EmergencyServiceViewSet(viewsets.ReadOnlyModelViewSet):
    """Favqulodda xizmatlar API"""
    queryset = EmergencyService.objects.filter(is_active=True)
    serializer_class = EmergencyServiceSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ['service_type', 'location']
    search_fields = ['name', 'description']


class EmergencyCallViewSet(viewsets.ModelViewSet):
    """Favqulodda qo'ng'iroqlar API"""
    queryset = EmergencyCall.objects.all()
    serializer_class = EmergencyCallSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['emergency_service', 'status']
    
    def perform_create(self, serializer):
        serializer.save()
    
    @action(detail=True, methods=['post'])
    def update_status(self, request, pk=None):
        """Qo'ng'iroq holatini yangilash"""
        emergency_call = self.get_object()
        new_status = request.data.get('status')
        if new_status in [choice[0] for choice in EmergencyCall.STATUS_CHOICES]:
            emergency_call.status = new_status
            emergency_call.save()
            return Response({'status': 'updated'})
        return Response({'error': 'Noto\'g\'ri holat'}, status=status.HTTP_400_BAD_REQUEST)
