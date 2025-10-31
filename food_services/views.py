from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import Restaurant, MenuCategory, MenuItem, RestaurantReview, Order, OrderItem
from .serializers import (
    RestaurantSerializer, MenuCategorySerializer, MenuItemSerializer,
    RestaurantReviewSerializer, OrderSerializer, OrderItemSerializer
)
from .filters import RestaurantFilter


class RestaurantViewSet(viewsets.ReadOnlyModelViewSet):
    """Restoranlar API"""
    queryset = Restaurant.objects.filter(is_active=True)
    serializer_class = RestaurantSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = RestaurantFilter
    search_fields = ['name', 'description', 'cuisine_type']
    ordering_fields = ['rating', 'created_at', 'name']
    ordering = ['-rating']
    
    @action(detail=True, methods=['get'])
    def menu(self, request, pk=None):
        """Restoran menyusini olish"""
        restaurant = self.get_object()
        categories = restaurant.menu_categories.all()
        serializer = MenuCategorySerializer(categories, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def add_review(self, request, pk=None):
        """Restoranga sharh qo'shish"""
        restaurant = self.get_object()
        serializer = RestaurantReviewSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(restaurant=restaurant, user=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class MenuCategoryViewSet(viewsets.ReadOnlyModelViewSet):
    """Menyu kategoriyalari API"""
    queryset = MenuCategory.objects.all()
    serializer_class = MenuCategorySerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['restaurant']


class MenuItemViewSet(viewsets.ReadOnlyModelViewSet):
    """Menyu elementlari API"""
    queryset = MenuItem.objects.filter(is_available=True)
    serializer_class = MenuItemSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ['category', 'is_vegetarian', 'is_halal']
    search_fields = ['name', 'description']


class OrderViewSet(viewsets.ModelViewSet):
    """Buyurtmalar API"""
    serializer_class = OrderSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['restaurant', 'status', 'customer_phone']
    queryset = Order.objects.none()
    
    def get_queryset(self):
        if self.request.user.is_staff:
            return Order.objects.all()
        return Order.objects.none()
    
    def perform_create(self, serializer):
        serializer.save()
    
    @action(detail=True, methods=['post'])
    def update_status(self, request, pk=None):
        """Buyurtma holatini yangilash"""
        order = self.get_object()
        new_status = request.data.get('status')
        if new_status in [choice[0] for choice in Order.STATUS_CHOICES]:
            order.status = new_status
            order.save()
            return Response({'status': 'updated'})
        return Response({'error': 'Noto\'g\'ri holat'}, status=status.HTTP_400_BAD_REQUEST)
