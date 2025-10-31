from django.contrib import admin
from .models import BeautySalon, Service, Master, Appointment, BeautySalonReview


class ServiceInline(admin.TabularInline):
    model = Service
    extra = 0


class MasterInline(admin.TabularInline):
    model = Master
    extra = 0


@admin.register(BeautySalon)
class BeautySalonAdmin(admin.ModelAdmin):
    list_display = ['name', 'salon_type', 'price_range', 'rating', 'accepts_appointments', 'is_active']
    list_filter = ['salon_type', 'price_range', 'accepts_appointments', 'is_active']
    search_fields = ['name', 'description', 'phone']
    inlines = [ServiceInline, MasterInline]


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['name', 'salon', 'price', 'duration', 'category', 'is_available']
    list_filter = ['is_available', 'category', 'salon']
    search_fields = ['name', 'description']


@admin.register(Master)
class MasterAdmin(admin.ModelAdmin):
    list_display = ['name', 'salon', 'specialization', 'experience_years', 'is_available']
    list_filter = ['is_available', 'salon']
    search_fields = ['name', 'specialization']


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ['salon', 'customer_name', 'customer_phone', 'appointment_date', 'status']
    list_filter = ['status', 'appointment_date', 'salon']
    search_fields = ['customer_name', 'customer_phone']


@admin.register(BeautySalonReview)
class BeautySalonReviewAdmin(admin.ModelAdmin):
    list_display = ['salon', 'user', 'rating', 'created_at']
    list_filter = ['rating', 'created_at']
    search_fields = ['salon__name', 'user__username', 'comment']
