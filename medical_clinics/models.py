from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from core.models import BaseService, Review


class MedicalClinic(BaseService):
    """Tibbiy klinika modeli"""
    clinic_type = models.CharField(
        max_length=50,
        choices=[
            ('dental', 'Stomatologiya'),
            ('general', 'Umumiy tibbiyot'),
            ('specialized', 'Ixtisoslashtirilgan'),
            ('emergency', 'Favqulodda yordam'),
        ],
        default='general',
        verbose_name="Klinika turi"
    )
    specialties = models.JSONField(default=list, verbose_name="Ixtisosliklar")
    working_hours = models.JSONField(default=dict, verbose_name="Ish vaqti")
    accepts_insurance = models.BooleanField(default=False, verbose_name="Sug'urta qabul qiladi")
    emergency_available = models.BooleanField(default=False, verbose_name="Favqulodda yordam mavjud")
    image = models.ImageField(upload_to='medical_clinics/', blank=True, verbose_name="Rasm")
    
    class Meta:
        verbose_name = "Tibbiy klinika"
        verbose_name_plural = "Tibbiy klinikalar"


class Doctor(models.Model):
    """Shifokor modeli"""
    clinic = models.ForeignKey(MedicalClinic, on_delete=models.CASCADE, related_name='doctors')
    name = models.CharField(max_length=100, verbose_name="Ism")
    specialization = models.CharField(max_length=200, verbose_name="Mutaxassislik")
    experience_years = models.PositiveIntegerField(verbose_name="Tajriba (yil)")
    education = models.TextField(verbose_name="Ta'lim")
    phone = models.CharField(max_length=20, verbose_name="Telefon")
    image = models.ImageField(upload_to='doctors/', blank=True, verbose_name="Rasm")
    is_available = models.BooleanField(default=True, verbose_name="Mavjud")
    
    class Meta:
        verbose_name = "Shifokor"
        verbose_name_plural = "Shifokorlar"
    
    def __str__(self):
        return f"{self.clinic.name} - {self.name}"


class Service(models.Model):
    """Xizmat modeli"""
    clinic = models.ForeignKey(MedicalClinic, on_delete=models.CASCADE, related_name='services')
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
        return f"{self.clinic.name} - {self.name}"


class Appointment(models.Model):
    """Navbat modeli"""
    STATUS_CHOICES = [
        ('pending', 'Kutilmoqda'),
        ('confirmed', 'Tasdiqlangan'),
        ('in_progress', 'Jarayonda'),
        ('completed', 'Yakunlangan'),
        ('cancelled', 'Bekor qilingan'),
    ]
    
    clinic = models.ForeignKey(MedicalClinic, on_delete=models.CASCADE, related_name='appointments')
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='appointments')
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name='appointments')
    patient_name = models.CharField(max_length=100, verbose_name="Bemor ismi")
    patient_phone = models.CharField(max_length=20, verbose_name="Bemor telefoni")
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
        return f"{self.clinic.name} - {self.patient_name} - {self.appointment_date}"


class MedicalClinicReview(Review):
    """Tibbiy klinika sharhi"""
    clinic = models.ForeignKey(MedicalClinic, on_delete=models.CASCADE, related_name='reviews')
    
    class Meta:
        verbose_name = "Klinika sharhi"
        verbose_name_plural = "Klinika sharhlari"
