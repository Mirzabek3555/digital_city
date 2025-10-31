from django.contrib import admin
from .models import ServiceCategory, Location


@admin.register(ServiceCategory)
class ServiceCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'is_active', 'color']
    list_filter = ['is_active']
    search_fields = ['name', 'description']


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = ['name', 'district', 'region', 'address']
    list_filter = ['region', 'district']
    search_fields = ['name', 'address', 'district', 'region']
