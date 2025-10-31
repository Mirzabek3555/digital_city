from django.db import models
from django.contrib.auth.models import User
from core.models import Location


class AnnouncementCategory(models.Model):
    """E'lon kategoriyasi"""
    name = models.CharField(max_length=100, verbose_name="Kategoriya nomi")
    description = models.TextField(verbose_name="Tavsif")
    icon = models.CharField(max_length=50, blank=True, verbose_name="Icon")
    color = models.CharField(max_length=7, default="#007bff", verbose_name="Rang")
    is_active = models.BooleanField(default=True, verbose_name="Faol")
    
    class Meta:
        verbose_name = "E'lon kategoriyasi"
        verbose_name_plural = "E'lon kategoriyalari"
    
    def __str__(self):
        return self.name


class Announcement(models.Model):
    """E'lon modeli"""
    ANNOUNCEMENT_TYPES = [
        ('job', 'Ish o\'rinlari'),
        ('sale', 'Sotuvlar'),
        ('rent', 'Ijaraga berish'),
        ('buy', 'Sotib olish'),
        ('service', 'Xizmatlar'),
        ('event', 'Tadbir'),
        ('other', 'Boshqa'),
    ]
    
    STATUS_CHOICES = [
        ('pending', 'Kutilmoqda'),
        ('approved', 'Tasdiqlangan'),
        ('rejected', 'Rad etilgan'),
        ('expired', 'Muddati o\'tgan'),
    ]
    
    category = models.ForeignKey(AnnouncementCategory, on_delete=models.CASCADE, related_name='announcements')
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='announcements')
    title = models.CharField(max_length=200, verbose_name="Sarlavha")
    description = models.TextField(verbose_name="Tavsif")
    announcement_type = models.CharField(max_length=20, choices=ANNOUNCEMENT_TYPES, verbose_name="E'lon turi")
    location = models.ForeignKey(Location, on_delete=models.CASCADE, verbose_name="Joylashuv")
    address = models.TextField(verbose_name="To'liq manzil")
    price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name="Narx")
    contact_phone = models.CharField(max_length=20, verbose_name="Aloqa telefoni")
    contact_email = models.EmailField(blank=True, verbose_name="Aloqa email")
    images = models.JSONField(default=list, verbose_name="Rasmlar")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name="Holat")
    is_featured = models.BooleanField(default=False, verbose_name="Tavsiya etilgan")
    views_count = models.PositiveIntegerField(default=0, verbose_name="Ko'rishlar soni")
    expires_at = models.DateTimeField(null=True, blank=True, verbose_name="Muddati")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaqt")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Yangilangan vaqt")
    
    class Meta:
        verbose_name = "E'lon"
        verbose_name_plural = "E'lonlar"
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.title} - {self.author.username}"


class AnnouncementView(models.Model):
    """E'lon ko'rish modeli"""
    announcement = models.ForeignKey(Announcement, on_delete=models.CASCADE, related_name='views')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='announcement_views', null=True, blank=True)
    ip_address = models.GenericIPAddressField(verbose_name="IP manzil")
    viewed_at = models.DateTimeField(auto_now_add=True, verbose_name="Ko'rilgan vaqt")
    
    class Meta:
        verbose_name = "E'lon ko'rish"
        verbose_name_plural = "E'lon ko'rishlar"
        unique_together = ['announcement', 'ip_address']
    
    def __str__(self):
        return f"{self.announcement.title} - {self.ip_address}"


class AnnouncementFavorite(models.Model):
    """E'lon sevimlilari"""
    announcement = models.ForeignKey(Announcement, on_delete=models.CASCADE, related_name='favorites')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='favorite_announcements')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaqt")
    
    class Meta:
        verbose_name = "Sevimli e'lon"
        verbose_name_plural = "Sevimli e'lonlar"
        unique_together = ['announcement', 'user']
    
    def __str__(self):
        return f"{self.announcement.title} - {self.user.username}"
