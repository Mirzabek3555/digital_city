from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from core.models import BaseService, Review


class CleaningService(BaseService):
    """Tozalash xizmati modeli"""
    service_type = models.CharField(
        max_length=50,
        choices=[
            ('house_cleaning', 'Uy tozalash'),
            ('office_cleaning', 'Ofis tozalash'),
            ('laundry', 'Kir yuvish'),
            ('carpet_cleaning', 'Gilam tozalash'),
            ('window_cleaning', 'Oyna tozalash'),
            ('deep_cleaning', 'Chuqur tozalash'),
            ('other', 'Boshqa'),
        ],
        default='house_cleaning',
        verbose_name="Xizmat turi"
    )
    services_offered = models.JSONField(default=list, verbose_name="Taklif etiladigan xizmatlar")
    working_hours = models.JSONField(default=dict, verbose_name="Ish vaqti")
    price_per_hour = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Narx (soat uchun)")
    min_duration = models.PositiveIntegerField(default=1, verbose_name="Minimal davomiylik (soat)")
    equipment_provided = models.BooleanField(default=True, verbose_name="Asboblar taqdim etiladi")
    eco_friendly = models.BooleanField(default=False, verbose_name="Ekologik toza")
    image = models.ImageField(upload_to='cleaning_services/', blank=True, verbose_name="Rasm")
    
    class Meta:
        verbose_name = "Tozalash xizmati"
        verbose_name_plural = "Tozalash xizmatlari"


class Cleaner(models.Model):
    """Tozalovchi modeli"""
    cleaning_service = models.ForeignKey(CleaningService, on_delete=models.CASCADE, related_name='cleaners')
    name = models.CharField(max_length=100, verbose_name="Ism")
    phone = models.CharField(max_length=20, verbose_name="Telefon")
    experience_years = models.PositiveIntegerField(verbose_name="Tajriba (yil)")
    specialization = models.CharField(max_length=200, verbose_name="Mutaxassislik")
    image = models.ImageField(upload_to='cleaners/', blank=True, verbose_name="Rasm")
    is_available = models.BooleanField(default=True, verbose_name="Mavjud")
    
    class Meta:
        verbose_name = "Tozalovchi"
        verbose_name_plural = "Tozalovchilar"
    
    def __str__(self):
        return f"{self.cleaning_service.name} - {self.name}"


class Service(models.Model):
    """Xizmat modeli"""
    cleaning_service = models.ForeignKey(CleaningService, on_delete=models.CASCADE, related_name='services')
    name = models.CharField(max_length=200, verbose_name="Xizmat nomi")
    description = models.TextField(verbose_name="Tavsif")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Narx")
    duration = models.PositiveIntegerField(verbose_name="Davomiyligi (soat)")
    category = models.CharField(max_length=100, verbose_name="Kategoriya")
    is_available = models.BooleanField(default=True, verbose_name="Mavjud")
    
    class Meta:
        verbose_name = "Xizmat"
        verbose_name_plural = "Xizmatlar"
    
    def __str__(self):
        return f"{self.cleaning_service.name} - {self.name}"


class Appointment(models.Model):
    """Navbat modeli"""
    STATUS_CHOICES = [
        ('pending', 'Kutilmoqda'),
        ('confirmed', 'Tasdiqlangan'),
        ('in_progress', 'Jarayonda'),
        ('completed', 'Yakunlangan'),
        ('cancelled', 'Bekor qilingan'),
    ]
    
    cleaning_service = models.ForeignKey(CleaningService, on_delete=models.CASCADE, related_name='appointments')
    cleaner = models.ForeignKey(Cleaner, on_delete=models.CASCADE, related_name='appointments')
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name='appointments')
    customer_name = models.CharField(max_length=100, verbose_name="Mijoz ismi")
    customer_phone = models.CharField(max_length=20, verbose_name="Mijoz telefoni")
    address = models.TextField(verbose_name="Manzil")
    appointment_date = models.DateField(verbose_name="Navbat sanasi")
    appointment_time = models.TimeField(verbose_name="Navbat vaqti")
    duration = models.PositiveIntegerField(verbose_name="Davomiylik (soat)")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name="Holat")
    notes = models.TextField(blank=True, verbose_name="Izohlar")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaqt")
    
    class Meta:
        verbose_name = "Navbat"
        verbose_name_plural = "Navbatlar"
        ordering = ['appointment_date', 'appointment_time']
    
    def __str__(self):
        return f"{self.cleaning_service.name} - {self.customer_name} - {self.appointment_date}"


class CleaningServiceReview(Review):
    """Tozalash xizmati sharhi"""
    cleaning_service = models.ForeignKey(CleaningService, on_delete=models.CASCADE, related_name='reviews')
    
    class Meta:
        verbose_name = "Tozalash sharhi"
        verbose_name_plural = "Tozalash sharhlari"
