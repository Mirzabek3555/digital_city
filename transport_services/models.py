from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from core.models import BaseService, Review


class TransportService(BaseService):
    """Transport xizmati modeli"""
    service_type = models.CharField(
        max_length=50,
        choices=[
            ('taxi', 'Taxi'),
            ('delivery', 'Yetkazib berish'),
            ('auto_service', 'Avto servis'),
            ('rental', 'Ijaraga berish'),
            ('other', 'Boshqa'),
        ],
        default='taxi',
        verbose_name="Xizmat turi"
    )
    vehicle_types = models.JSONField(default=list, verbose_name="Transport turlari")
    working_hours = models.JSONField(default=dict, verbose_name="Ish vaqti")
    price_per_km = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Narx (km uchun)")
    min_fare = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name="Minimal to'lov")
    accepts_online_payment = models.BooleanField(default=True, verbose_name="Online to'lov qabul qiladi")
    emergency_available = models.BooleanField(default=False, verbose_name="Favqulodda xizmat mavjud")
    image = models.ImageField(upload_to='transport_services/', blank=True, verbose_name="Rasm")
    
    class Meta:
        verbose_name = "Transport xizmati"
        verbose_name_plural = "Transport xizmatlari"


class Driver(models.Model):
    """Haydovchi modeli"""
    transport_service = models.ForeignKey(TransportService, on_delete=models.CASCADE, related_name='drivers')
    name = models.CharField(max_length=100, verbose_name="Ism")
    phone = models.CharField(max_length=20, verbose_name="Telefon")
    license_number = models.CharField(max_length=50, verbose_name="Haydovchilik guvohnomasi")
    experience_years = models.PositiveIntegerField(verbose_name="Tajriba (yil)")
    vehicle_type = models.CharField(max_length=100, verbose_name="Transport turi")
    vehicle_number = models.CharField(max_length=20, verbose_name="Transport raqami")
    image = models.ImageField(upload_to='drivers/', blank=True, verbose_name="Rasm")
    is_available = models.BooleanField(default=True, verbose_name="Mavjud")
    
    class Meta:
        verbose_name = "Haydovchi"
        verbose_name_plural = "Haydovchilar"
    
    def __str__(self):
        return f"{self.transport_service.name} - {self.name}"


class Ride(models.Model):
    """Sayohat modeli"""
    STATUS_CHOICES = [
        ('pending', 'Kutilmoqda'),
        ('confirmed', 'Tasdiqlangan'),
        ('in_progress', 'Jarayonda'),
        ('completed', 'Yakunlangan'),
        ('cancelled', 'Bekor qilingan'),
    ]
    
    transport_service = models.ForeignKey(TransportService, on_delete=models.CASCADE, related_name='rides')
    driver = models.ForeignKey(Driver, on_delete=models.CASCADE, related_name='rides', null=True, blank=True)
    customer_name = models.CharField(max_length=100, verbose_name="Mijoz ismi")
    customer_phone = models.CharField(max_length=20, verbose_name="Mijoz telefoni")
    pickup_address = models.TextField(verbose_name="Olish manzili")
    destination_address = models.TextField(verbose_name="Borish manzili")
    pickup_time = models.DateTimeField(verbose_name="Olish vaqti")
    estimated_duration = models.PositiveIntegerField(verbose_name="Taxminiy vaqt (daqiqa)")
    distance = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Masofa (km)")
    fare = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="To'lov")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name="Holat")
    notes = models.TextField(blank=True, verbose_name="Izohlar")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaqt")
    
    class Meta:
        verbose_name = "Sayohat"
        verbose_name_plural = "Sayohatlar"
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.transport_service.name} - {self.customer_name} - {self.pickup_time}"


class TransportServiceReview(Review):
    """Transport xizmati sharhi"""
    transport_service = models.ForeignKey(TransportService, on_delete=models.CASCADE, related_name='reviews')
    
    class Meta:
        verbose_name = "Transport sharhi"
        verbose_name_plural = "Transport sharhlari"
