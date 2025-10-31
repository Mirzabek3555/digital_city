from django.contrib import admin
from .models import MedicalClinic, Doctor, Service, Appointment, MedicalClinicReview


class ServiceInline(admin.TabularInline):
    model = Service
    extra = 0


class DoctorInline(admin.TabularInline):
    model = Doctor
    extra = 0


@admin.register(MedicalClinic)
class MedicalClinicAdmin(admin.ModelAdmin):
    list_display = ['name', 'clinic_type', 'rating', 'accepts_insurance', 'emergency_available', 'is_active']
    list_filter = ['clinic_type', 'accepts_insurance', 'emergency_available', 'is_active']
    search_fields = ['name', 'description', 'phone']
    inlines = [ServiceInline, DoctorInline]


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ['name', 'clinic', 'specialization', 'experience_years', 'is_available']
    list_filter = ['is_available', 'clinic']
    search_fields = ['name', 'specialization']


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['name', 'clinic', 'price', 'duration', 'category', 'is_available']
    list_filter = ['is_available', 'category', 'clinic']
    search_fields = ['name', 'description']


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ['clinic', 'patient_name', 'patient_phone', 'appointment_date', 'status']
    list_filter = ['status', 'appointment_date', 'clinic']
    search_fields = ['patient_name', 'patient_phone']


@admin.register(MedicalClinicReview)
class MedicalClinicReviewAdmin(admin.ModelAdmin):
    list_display = ['clinic', 'user', 'rating', 'created_at']
    list_filter = ['rating', 'created_at']
    search_fields = ['clinic__name', 'user__username', 'comment']
