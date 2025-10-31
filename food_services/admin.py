from django.contrib import admin
from .models import Restaurant, MenuCategory, MenuItem, RestaurantReview, Order, OrderItem


class MenuItemInline(admin.TabularInline):
    model = MenuItem
    extra = 0


class MenuCategoryInline(admin.TabularInline):
    model = MenuCategory
    extra = 0


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0


@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):
    list_display = ['name', 'cuisine_type', 'price_range', 'rating', 'delivery_available', 'is_active']
    list_filter = ['cuisine_type', 'price_range', 'delivery_available', 'is_active']
    search_fields = ['name', 'description', 'phone']
    inlines = [MenuCategoryInline]


@admin.register(MenuCategory)
class MenuCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'restaurant', 'order']
    list_filter = ['restaurant']
    search_fields = ['name', 'description']
    inlines = [MenuItemInline]


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price', 'is_available', 'is_vegetarian', 'is_halal']
    list_filter = ['is_available', 'is_vegetarian', 'is_halal', 'category__restaurant']
    search_fields = ['name', 'description']


@admin.register(RestaurantReview)
class RestaurantReviewAdmin(admin.ModelAdmin):
    list_display = ['restaurant', 'user', 'rating', 'created_at']
    list_filter = ['rating', 'created_at']
    search_fields = ['restaurant__name', 'user__username', 'comment']


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['restaurant', 'customer_name', 'customer_phone', 'total_amount', 'status', 'created_at']
    list_filter = ['status', 'created_at', 'restaurant']
    search_fields = ['customer_name', 'customer_phone', 'delivery_address']
    inlines = [OrderItemInline]


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ['order', 'menu_item', 'quantity', 'price']
    list_filter = ['order__restaurant', 'order__status']
    search_fields = ['order__customer_name', 'menu_item__name']
