from django.contrib import admin
from .models import HomeService, ServiceProvider, Service, Appointment, HomeServiceReview


class ServiceInline(admin.TabularInline):
    model = Service
    extra = 0


class ServiceProviderInline(admin.TabularInline):
    model = ServiceProvider
    extra = 0


@admin.register(HomeService)
class HomeServiceAdmin(admin.ModelAdmin):
    list_display = ['name', 'service_type', 'price_range', 'rating', 'accepts_appointments', 'is_active']
    list_filter = ['service_type', 'price_range', 'accepts_appointments', 'emergency_available', 'is_active']
    search_fields = ['name', 'description', 'phone']
    inlines = [ServiceInline, ServiceProviderInline]


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['name', 'home_service', 'price', 'duration', 'category', 'is_available']
    list_filter = ['is_available', 'category', 'home_service']
    search_fields = ['name', 'description']


@admin.register(ServiceProvider)
class ServiceProviderAdmin(admin.ModelAdmin):
    list_display = ['name', 'home_service', 'specialization', 'experience_years', 'is_available']
    list_filter = ['is_available', 'home_service']
    search_fields = ['name', 'specialization']


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ['home_service', 'customer_name', 'customer_phone', 'appointment_date', 'status']
    list_filter = ['status', 'appointment_date', 'home_service']
    search_fields = ['customer_name', 'customer_phone']


@admin.register(HomeServiceReview)
class HomeServiceReviewAdmin(admin.ModelAdmin):
    list_display = ['home_service', 'user', 'rating', 'created_at']
    list_filter = ['rating', 'created_at']
    search_fields = ['home_service__name', 'user__username', 'comment']
