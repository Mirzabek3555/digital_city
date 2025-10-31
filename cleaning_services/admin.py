from django.contrib import admin
from .models import CleaningService, Cleaner, Service, Appointment, CleaningServiceReview


class ServiceInline(admin.TabularInline):
    model = Service
    extra = 0


class CleanerInline(admin.TabularInline):
    model = Cleaner
    extra = 0


@admin.register(CleaningService)
class CleaningServiceAdmin(admin.ModelAdmin):
    list_display = ['name', 'service_type', 'rating', 'equipment_provided', 'eco_friendly', 'is_active']
    list_filter = ['service_type', 'equipment_provided', 'eco_friendly', 'is_active']
    search_fields = ['name', 'description', 'phone']
    inlines = [ServiceInline, CleanerInline]


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['name', 'cleaning_service', 'price', 'duration', 'category', 'is_available']
    list_filter = ['is_available', 'category', 'cleaning_service']
    search_fields = ['name', 'description']


@admin.register(Cleaner)
class CleanerAdmin(admin.ModelAdmin):
    list_display = ['name', 'cleaning_service', 'specialization', 'experience_years', 'is_available']
    list_filter = ['is_available', 'cleaning_service']
    search_fields = ['name', 'specialization']


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ['cleaning_service', 'customer_name', 'customer_phone', 'appointment_date', 'status']
    list_filter = ['status', 'appointment_date', 'cleaning_service']
    search_fields = ['customer_name', 'customer_phone']


@admin.register(CleaningServiceReview)
class CleaningServiceReviewAdmin(admin.ModelAdmin):
    list_display = ['cleaning_service', 'user', 'rating', 'created_at']
    list_filter = ['rating', 'created_at']
    search_fields = ['cleaning_service__name', 'user__username', 'comment']
