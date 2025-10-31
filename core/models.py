from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator


class Location(models.Model):
    """Joylashuv modeli"""
    name = models.CharField(max_length=200, verbose_name="Joylashuv nomi")
    latitude = models.DecimalField(max_digits=9, decimal_places=6, verbose_name="Kenglik")
    longitude = models.DecimalField(max_digits=9, decimal_places=6, verbose_name="Uzunlik")
    address = models.TextField(verbose_name="To'liq manzil")
    district = models.CharField(max_length=100, verbose_name="Tuman/Shahar")
    region = models.CharField(max_length=100, verbose_name="Viloyat")
    
    class Meta:
        verbose_name = "Joylashuv"
        verbose_name_plural = "Joylashuvlar"
    
    def __str__(self):
        return self.name


class ServiceCategory(models.Model):
    """Xizmat kategoriyasi"""
    name = models.CharField(max_length=100, verbose_name="Kategoriya nomi")
    description = models.TextField(blank=True, verbose_name="Tavsif")
    icon = models.CharField(max_length=50, blank=True, verbose_name="Icon")
    color = models.CharField(max_length=7, default="#007bff", verbose_name="Rang")
    is_active = models.BooleanField(default=True, verbose_name="Faol")
    
    class Meta:
        verbose_name = "Xizmat kategoriyasi"
        verbose_name_plural = "Xizmat kategoriyalari"
    
    def __str__(self):
        return self.name


class BaseService(models.Model):
    """Asosiy xizmat modeli"""
    name = models.CharField(max_length=200, verbose_name="Xizmat nomi")
    description = models.TextField(verbose_name="Tavsif")
    location = models.ForeignKey(Location, on_delete=models.CASCADE, verbose_name="Joylashuv")
    phone = models.CharField(max_length=20, verbose_name="Telefon")
    email = models.EmailField(blank=True, verbose_name="Email")
    website = models.URLField(blank=True, verbose_name="Veb-sayt")
    rating = models.FloatField(
        default=0.0,
        validators=[MinValueValidator(0.0), MaxValueValidator(5.0)],
        verbose_name="Reyting"
    )
    review_count = models.PositiveIntegerField(default=0, verbose_name="Sharhlar soni")
    is_active = models.BooleanField(default=True, verbose_name="Faol")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaqt")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Yangilangan vaqt")
    
    class Meta:
        abstract = True
    
    def __str__(self):
        return self.name


class Review(models.Model):
    """Sharh modeli"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Foydalanuvchi")
    rating = models.PositiveIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        verbose_name="Reyting"
    )
    comment = models.TextField(verbose_name="Sharh")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaqt")
    
    class Meta:
        abstract = True
        verbose_name = "Sharh"
        verbose_name_plural = "Sharhlar"
    
    def __str__(self):
        return f"{self.user.username} - {self.rating} yulduz"
