from rest_framework import serializers
from .models import Restaurant, MenuCategory, MenuItem, RestaurantReview, Order, OrderItem


class MenuItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = MenuItem
        fields = [
            'id', 'name', 'description', 'price', 'image', 'is_available',
            'is_vegetarian', 'is_halal', 'preparation_time'
        ]


class MenuCategorySerializer(serializers.ModelSerializer):
    items = MenuItemSerializer(many=True, read_only=True)
    
    class Meta:
        model = MenuCategory
        fields = ['id', 'name', 'description', 'order', 'items']


class RestaurantReviewSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source='user.get_full_name', read_only=True)
    
    class Meta:
        model = RestaurantReview
        fields = ['id', 'user_name', 'rating', 'comment', 'created_at']


class RestaurantSerializer(serializers.ModelSerializer):
    menu_categories = MenuCategorySerializer(many=True, read_only=True)
    reviews = RestaurantReviewSerializer(many=True, read_only=True)
    location_name = serializers.CharField(source='location.name', read_only=True)
    
    class Meta:
        model = Restaurant
        fields = [
            'id', 'name', 'description', 'location', 'location_name',
            'phone', 'email', 'website', 'rating', 'review_count',
            'cuisine_type', 'price_range', 'delivery_available',
            'delivery_fee', 'min_order_amount', 'delivery_time',
            'working_hours', 'image', 'is_active', 'created_at',
            'menu_categories', 'reviews'
        ]


class OrderItemSerializer(serializers.ModelSerializer):
    menu_item_name = serializers.CharField(source='menu_item.name', read_only=True)
    
    class Meta:
        model = OrderItem
        fields = ['id', 'menu_item', 'menu_item_name', 'quantity', 'price']


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    restaurant_name = serializers.CharField(source='restaurant.name', read_only=True)
    
    class Meta:
        model = Order
        fields = [
            'id', 'restaurant', 'restaurant_name', 'customer_name',
            'customer_phone', 'delivery_address', 'total_amount',
            'status', 'notes', 'created_at', 'updated_at', 'items'
        ]
