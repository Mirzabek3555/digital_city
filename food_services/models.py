from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from core.models import BaseService, Review, Location


class Restaurant(BaseService):
    """Restoran modeli"""
    PRICE_RANGE_CHOICES = [
        ('$', '$ - Arzon'),
        ('$$', '$$ - O\'rtacha'),
        ('$$$', '$$$ - Qimmat'),
        ('$$$$', '$$$$ - Juda qimmat'),
    ]

    cuisine_type = models.CharField(max_length=100, verbose_name="Oshxona turi")
    price_range = models.CharField(
        max_length=10,
        choices=PRICE_RANGE_CHOICES,
        default='$$',
        verbose_name="Narx darajasi"
    )
    delivery_available = models.BooleanField(default=False, verbose_name="Yetkazib berish mavjud")
    delivery_fee = models.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        default=0, 
        verbose_name="Yetkazib berish haqi"
    )
    min_order_amount = models.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        default=0, 
        verbose_name="Minimal buyurtma miqdori"
    )
    delivery_time = models.PositiveIntegerField(
        default=30, 
        verbose_name="Yetkazib berish vaqti (daqiqa)"
    )
    working_hours = models.JSONField(default=dict, verbose_name="Ish vaqti")
    image = models.ImageField(upload_to='restaurants/', blank=True, verbose_name="Rasm")
    
    class Meta:
        verbose_name = "Restoran"
        verbose_name_plural = "Restoranlar"


class MenuCategory(models.Model):
    """Menyu kategoriyasi"""
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='menu_categories')
    name = models.CharField(max_length=100, verbose_name="Kategoriya nomi")
    description = models.TextField(blank=True, verbose_name="Tavsif")
    order = models.PositiveIntegerField(default=0, verbose_name="Tartib")
    
    class Meta:
        verbose_name = "Menyu kategoriyasi"
        verbose_name_plural = "Menyu kategoriyalari"
        ordering = ['order', 'name']
    
    def __str__(self):
        return f"{self.restaurant.name} - {self.name}"


class MenuItem(models.Model):
    """Menyu elementi"""
    category = models.ForeignKey(MenuCategory, on_delete=models.CASCADE, related_name='items')
    name = models.CharField(max_length=200, verbose_name="Taom nomi")
    description = models.TextField(verbose_name="Tavsif")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Narx")
    image = models.ImageField(upload_to='menu_items/', blank=True, verbose_name="Rasm")
    is_available = models.BooleanField(default=True, verbose_name="Mavjud")
    is_vegetarian = models.BooleanField(default=False, verbose_name="Vegetarian")
    is_halal = models.BooleanField(default=True, verbose_name="Halal")
    preparation_time = models.PositiveIntegerField(default=15, verbose_name="Tayyorlash vaqti (daqiqa)")
    order = models.PositiveIntegerField(default=0, verbose_name="Tartib")
    
    class Meta:
        verbose_name = "Menyu elementi"
        verbose_name_plural = "Menyu elementlari"
        ordering = ['order', 'name']
    
    def __str__(self):
        return f"{self.category.restaurant.name} - {self.name}"


class RestaurantReview(Review):
    """Restoran sharhi"""
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='reviews')
    
    class Meta:
        verbose_name = "Restoran sharhi"
        verbose_name_plural = "Restoran sharhlari"


class Order(models.Model):
    """Buyurtma modeli"""
    STATUS_CHOICES = [
        ('pending', 'Kutilmoqda'),
        ('confirmed', 'Tasdiqlangan'),
        ('preparing', 'Tayyorlanmoqda'),
        ('ready', 'Tayyor'),
        ('delivered', 'Yetkazilgan'),
        ('cancelled', 'Bekor qilingan'),
    ]
    
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='orders')
    customer_name = models.CharField(max_length=100, verbose_name="Mijoz ismi")
    customer_phone = models.CharField(max_length=20, verbose_name="Mijoz telefoni")
    delivery_address = models.TextField(verbose_name="Yetkazib berish manzili")
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Jami summa")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name="Holat")
    notes = models.TextField(blank=True, verbose_name="Izohlar")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaqt")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Yangilangan vaqt")
    
    class Meta:
        verbose_name = "Buyurtma"
        verbose_name_plural = "Buyurtmalar"
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.restaurant.name} - {self.customer_name} - {self.total_amount}"


class OrderItem(models.Model):
    """Buyurtma elementi"""
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    menu_item = models.ForeignKey(MenuItem, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(verbose_name="Miqdor")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Narx")
    
    class Meta:
        verbose_name = "Buyurtma elementi"
        verbose_name_plural = "Buyurtma elementlari"
    
    def __str__(self):
        return f"{self.order} - {self.menu_item.name} x{self.quantity}"
