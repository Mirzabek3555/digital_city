import django_filters
from .models import Restaurant


class RestaurantFilter(django_filters.FilterSet):
    """Restoranlar uchun filter"""
    cuisine_type = django_filters.CharFilter(field_name='cuisine_type', lookup_expr='icontains')
    price_range = django_filters.ChoiceFilter(choices=Restaurant.PRICE_RANGE_CHOICES)
    delivery_available = django_filters.BooleanFilter(field_name='delivery_available')
    min_rating = django_filters.NumberFilter(field_name='rating', lookup_expr='gte')
    max_delivery_fee = django_filters.NumberFilter(field_name='delivery_fee', lookup_expr='lte')
    
    class Meta:
        model = Restaurant
        fields = ['cuisine_type', 'price_range', 'delivery_available', 'min_rating', 'max_delivery_fee']
