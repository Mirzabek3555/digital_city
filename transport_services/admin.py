from django.contrib import admin
from .models import TransportService, Driver, Ride, TransportServiceReview


class DriverInline(admin.TabularInline):
    model = Driver
    extra = 0


@admin.register(TransportService)
class TransportServiceAdmin(admin.ModelAdmin):
    list_display = ['name', 'service_type', 'rating', 'accepts_online_payment', 'emergency_available', 'is_active']
    list_filter = ['service_type', 'accepts_online_payment', 'emergency_available', 'is_active']
    search_fields = ['name', 'description', 'phone']
    inlines = [DriverInline]


@admin.register(Driver)
class DriverAdmin(admin.ModelAdmin):
    list_display = ['name', 'transport_service', 'vehicle_type', 'vehicle_number', 'experience_years', 'is_available']
    list_filter = ['is_available', 'transport_service', 'vehicle_type']
    search_fields = ['name', 'vehicle_type', 'vehicle_number']


@admin.register(Ride)
class RideAdmin(admin.ModelAdmin):
    list_display = ['transport_service', 'customer_name', 'customer_phone', 'pickup_time', 'status']
    list_filter = ['status', 'pickup_time', 'transport_service']
    search_fields = ['customer_name', 'customer_phone']


@admin.register(TransportServiceReview)
class TransportServiceReviewAdmin(admin.ModelAdmin):
    list_display = ['transport_service', 'user', 'rating', 'created_at']
    list_filter = ['rating', 'created_at']
    search_fields = ['transport_service__name', 'user__username', 'comment']
