from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from core.models import BaseService, Review


class HomeService(BaseService):
    """Uyga chaqirish xizmati modeli"""
    service_type = models.CharField(
        max_length=50,
        choices=[
            ('barber', 'Sartarosh'),
            ('electrician', 'Elektrik'),
            ('plumber', 'Santexnik'),
            ('repair', 'Ta\'mir'),
            ('delivery', 'Yetkazib berish'),
            ('cleaning', 'Tozalash'),
            ('other', 'Boshqa'),
        ],
        default='other',
        verbose_name="Xizmat turi"
    )
    services_offered = models.JSONField(default=list, verbose_name="Taklif etiladigan xizmatlar")
    working_hours = models.JSONField(default=dict, verbose_name="Ish vaqti")
    price_range = models.CharField(
        max_length=10,
        choices=[
            ('$', '$ - Arzon'),
            ('$$', '$$ - O\'rtacha'),
            ('$$$', '$$$ - Qimmat'),
        ],
        default='$$',
        verbose_name="Narx darajasi"
    )
    accepts_appointments = models.BooleanField(default=True, verbose_name="Navbat qabul qiladi")
    emergency_available = models.BooleanField(default=False, verbose_name="Favqulodda xizmat mavjud")
    image = models.ImageField(upload_to='home_services/', blank=True, verbose_name="Rasm")
    
    class Meta:
        verbose_name = "Uyga chaqirish xizmati"
        verbose_name_plural = "Uyga chaqirish xizmatlari"


class ServiceProvider(models.Model):
    """Xizmat ko'rsatuvchi modeli"""
    home_service = models.ForeignKey(HomeService, on_delete=models.CASCADE, related_name='providers')
    name = models.CharField(max_length=100, verbose_name="Ism")
    specialization = models.CharField(max_length=200, verbose_name="Mutaxassislik")
    experience_years = models.PositiveIntegerField(verbose_name="Tajriba (yil)")
    phone = models.CharField(max_length=20, verbose_name="Telefon")
    image = models.ImageField(upload_to='service_providers/', blank=True, verbose_name="Rasm")
    is_available = models.BooleanField(default=True, verbose_name="Mavjud")
    
    class Meta:
        verbose_name = "Xizmat ko'rsatuvchi"
        verbose_name_plural = "Xizmat ko'rsatuvchilar"
    
    def __str__(self):
        return f"{self.home_service.name} - {self.name}"


class Service(models.Model):
    """Xizmat modeli"""
    home_service = models.ForeignKey(HomeService, on_delete=models.CASCADE, related_name='services')
    name = models.CharField(max_length=200, verbose_name="Xizmat nomi")
    description = models.TextField(verbose_name="Tavsif")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Narx")
    duration = models.PositiveIntegerField(verbose_name="Davomiyligi (daqiqa)")
    category = models.CharField(max_length=100, verbose_name="Kategoriya")
    is_available = models.BooleanField(default=True, verbose_name="Mavjud")
    
    class Meta:
        verbose_name = "Xizmat"
        verbose_name_plural = "Xizmatlar"
    
    def __str__(self):
        return f"{self.home_service.name} - {self.name}"


class Appointment(models.Model):
    """Navbat modeli"""
    STATUS_CHOICES = [
        ('pending', 'Kutilmoqda'),
        ('confirmed', 'Tasdiqlangan'),
        ('in_progress', 'Jarayonda'),
        ('completed', 'Yakunlangan'),
        ('cancelled', 'Bekor qilingan'),
    ]
    
    home_service = models.ForeignKey(HomeService, on_delete=models.CASCADE, related_name='appointments')
    service_provider = models.ForeignKey(ServiceProvider, on_delete=models.CASCADE, related_name='appointments')
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name='appointments')
    customer_name = models.CharField(max_length=100, verbose_name="Mijoz ismi")
    customer_phone = models.CharField(max_length=20, verbose_name="Mijoz telefoni")
    address = models.TextField(verbose_name="Manzil")
    appointment_date = models.DateField(verbose_name="Navbat sanasi")
    appointment_time = models.TimeField(verbose_name="Navbat vaqti")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name="Holat")
    notes = models.TextField(blank=True, verbose_name="Izohlar")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaqt")
    
    class Meta:
        verbose_name = "Navbat"
        verbose_name_plural = "Navbatlar"
        ordering = ['appointment_date', 'appointment_time']
    
    def __str__(self):
        return f"{self.home_service.name} - {self.customer_name} - {self.appointment_date}"


class HomeServiceReview(Review):
    """Uyga chaqirish xizmati sharhi"""
    home_service = models.ForeignKey(HomeService, on_delete=models.CASCADE, related_name='reviews')
    
    class Meta:
        verbose_name = "Xizmat sharhi"
        verbose_name_plural = "Xizmat sharhlari"
