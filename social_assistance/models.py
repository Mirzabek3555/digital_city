from django.db import models
from django.contrib.auth.models import User
from core.models import Location


class AssistanceCategory(models.Model):
    """Yordam kategoriyasi"""
    name = models.CharField(max_length=100, verbose_name="Kategoriya nomi")
    description = models.TextField(verbose_name="Tavsif")
    icon = models.CharField(max_length=50, blank=True, verbose_name="Icon")
    color = models.CharField(max_length=7, default="#007bff", verbose_name="Rang")
    is_active = models.BooleanField(default=True, verbose_name="Faol")
    
    class Meta:
        verbose_name = "Yordam kategoriyasi"
        verbose_name_plural = "Yordam kategoriyalari"
    
    def __str__(self):
        return self.name


class AssistanceRequest(models.Model):
    """Yordam so'rovi"""
    STATUS_CHOICES = [
        ('pending', 'Kutilmoqda'),
        ('in_progress', 'Jarayonda'),
        ('completed', 'Yakunlangan'),
        ('cancelled', 'Bekor qilingan'),
    ]
    
    URGENCY_CHOICES = [
        ('low', 'Past'),
        ('medium', 'O\'rtacha'),
        ('high', 'Yuqori'),
        ('urgent', 'Favqulodda'),
    ]
    
    category = models.ForeignKey(AssistanceCategory, on_delete=models.CASCADE, related_name='requests')
    requester = models.ForeignKey(User, on_delete=models.CASCADE, related_name='assistance_requests')
    title = models.CharField(max_length=200, verbose_name="Sarlavha")
    description = models.TextField(verbose_name="Tavsif")
    location = models.ForeignKey(Location, on_delete=models.CASCADE, verbose_name="Joylashuv")
    address = models.TextField(verbose_name="To'liq manzil")
    urgency = models.CharField(max_length=20, choices=URGENCY_CHOICES, default='medium', verbose_name="Shoshilinchlik")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name="Holat")
    contact_phone = models.CharField(max_length=20, verbose_name="Aloqa telefoni")
    images = models.JSONField(default=list, verbose_name="Rasmlar")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaqt")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Yangilangan vaqt")
    
    class Meta:
        verbose_name = "Yordam so'rovi"
        verbose_name_plural = "Yordam so'rovlari"
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.title} - {self.requester.username}"


class Volunteer(models.Model):
    """Volontyor modeli"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='volunteer_profile')
    phone = models.CharField(max_length=20, verbose_name="Telefon")
    location = models.ForeignKey(Location, on_delete=models.CASCADE, verbose_name="Joylashuv")
    skills = models.JSONField(default=list, verbose_name="Ko'nikmalar")
    availability = models.JSONField(default=dict, verbose_name="Mavjudlik")
    is_active = models.BooleanField(default=True, verbose_name="Faol")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaqt")
    
    class Meta:
        verbose_name = "Volontyor"
        verbose_name_plural = "Volontyorlar"
    
    def __str__(self):
        return f"{self.user.get_full_name()} - Volontyor"


class AssistanceOffer(models.Model):
    """Yordam taklifi"""
    STATUS_CHOICES = [
        ('pending', 'Kutilmoqda'),
        ('accepted', 'Qabul qilingan'),
        ('rejected', 'Rad etilgan'),
        ('completed', 'Yakunlangan'),
    ]
    
    request = models.ForeignKey(AssistanceRequest, on_delete=models.CASCADE, related_name='offers')
    volunteer = models.ForeignKey(Volunteer, on_delete=models.CASCADE, related_name='offers')
    message = models.TextField(verbose_name="Xabar")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name="Holat")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaqt")
    
    class Meta:
        verbose_name = "Yordam taklifi"
        verbose_name_plural = "Yordam takliflari"
        unique_together = ['request', 'volunteer']
    
    def __str__(self):
        return f"{self.request.title} - {self.volunteer.user.get_full_name()}"


class Donation(models.Model):
    """Xayriya modeli"""
    DONATION_TYPES = [
        ('money', 'Pul'),
        ('food', 'Ovqat'),
        ('clothes', 'Kiyim'),
        ('medicine', 'Dori'),
        ('other', 'Boshqa'),
    ]
    
    donor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='donations')
    title = models.CharField(max_length=200, verbose_name="Sarlavha")
    description = models.TextField(verbose_name="Tavsif")
    donation_type = models.CharField(max_length=20, choices=DONATION_TYPES, verbose_name="Xayriya turi")
    amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name="Miqdor")
    location = models.ForeignKey(Location, on_delete=models.CASCADE, verbose_name="Joylashuv")
    contact_phone = models.CharField(max_length=20, verbose_name="Aloqa telefoni")
    is_available = models.BooleanField(default=True, verbose_name="Mavjud")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaqt")
    
    class Meta:
        verbose_name = "Xayriya"
        verbose_name_plural = "Xayriyalar"
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.title} - {self.donor.username}"
