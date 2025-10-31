from django.db import models
from core.models import Location


class EmergencyService(models.Model):
    """Favqulodda xizmat modeli"""
    SERVICE_TYPES = [
        ('police', 'Politsiya - 102'),
        ('ambulance', 'Tez yordam - 103'),
        ('fire', 'O\'t o\'chirish - 101'),
        ('gas', 'Gaz xizmati - 1050'),
        ('other', 'Boshqa'),
    ]
    
    name = models.CharField(max_length=200, verbose_name="Xizmat nomi")
    service_type = models.CharField(max_length=20, choices=SERVICE_TYPES, verbose_name="Xizmat turi")
    phone_number = models.CharField(max_length=20, verbose_name="Telefon raqami")
    location = models.ForeignKey(Location, on_delete=models.CASCADE, verbose_name="Joylashuv")
    description = models.TextField(verbose_name="Tavsif")
    is_active = models.BooleanField(default=True, verbose_name="Faol")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaqt")
    
    class Meta:
        verbose_name = "Favqulodda xizmat"
        verbose_name_plural = "Favqulodda xizmatlar"
    
    def __str__(self):
        return f"{self.name} - {self.phone_number}"


class EmergencyCall(models.Model):
    """Favqulodda qo'ng'iroq modeli"""
    STATUS_CHOICES = [
        ('pending', 'Kutilmoqda'),
        ('in_progress', 'Jarayonda'),
        ('completed', 'Yakunlangan'),
        ('cancelled', 'Bekor qilingan'),
    ]
    
    emergency_service = models.ForeignKey(EmergencyService, on_delete=models.CASCADE, related_name='calls')
    caller_name = models.CharField(max_length=100, verbose_name="Qo'ng'iroq qiluvchi ismi")
    caller_phone = models.CharField(max_length=20, verbose_name="Qo'ng'iroq qiluvchi telefoni")
    location = models.CharField(max_length=200, verbose_name="Voqea joyi")
    description = models.TextField(verbose_name="Voqea tavsifi")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name="Holat")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaqt")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Yangilangan vaqt")
    
    class Meta:
        verbose_name = "Favqulodda qo'ng'iroq"
        verbose_name_plural = "Favqulodda qo'ng'iroqlar"
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.emergency_service.name} - {self.caller_name} - {self.created_at}"
