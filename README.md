# Raqamli Tuproqqal'a - Digital Services Platform

Bu loyiha shahringizdagi barcha xizmatlarni bir joyda to'plagan innovatsion platforma.

## Xususiyatlar

- **Ovqatlanish joylari** - Restoranlar, kafelar, fast food va boshqa ovqatlanish joylari
- **Sartarosh / Go'zallik saloni** - Online navbat olish, manzil, ish vaqti
- **Stomatologiya / Klinikalar** - Shifokor jadvali, navbat olish, xizmat narxlari
- **Uyga chaqirish xizmatlari** - Sartarosh, ustalar, yetkazib beruvchilar
- **Transport / Taxi** - Yaqin taxi yoki servis markazlari
- **Tozalash / Maishiy xizmatlar** - Kir yuvish, uyni tozalash, texnika ta'miri
- **Ijtimoiy yordam / Volontyorlik** - Ehtiyojmandlarga yordam ulashish tizimi
- **Mahalliy e'lonlar** - Ish o'rinlari, sotuvlar, e'lonlar
- **Favqulodda xizmatlar** - 103, 101, 102, 1050 va joylashuv bo'yicha tez qo'ng'iroq

## Texnologiyalar

- Django 4.2.7
- Django REST Framework
- PostgreSQL/SQLite
- Bootstrap 5
- Font Awesome

## O'rnatish

1. Virtual environment yarating:
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# yoki
venv\Scripts\activate  # Windows
```

2. Kerakli paketlarni o'rnating:
```bash
pip install -r requirements.txt
```

3. Ma'lumotlar bazasini yarating:
```bash
python manage.py migrate
```

4. Superuser yarating:
```bash
python manage.py createsuperuser
```

5. Loyihani ishga tushiring:
```bash
python manage.py runserver
```

## API Endpoints

- `/api/` - Asosiy API
- `/api/food/` - Ovqatlanish xizmatlari
- `/api/beauty/` - Go'zallik salonlari
- `/api/medical/` - Tibbiy klinikalar
- `/api/home/` - Uyga chaqirish xizmatlari
- `/api/transport/` - Transport xizmatlari
- `/api/cleaning/` - Tozalash xizmatlari
- `/api/social/` - Ijtimoiy yordam
- `/api/announcements/` - Mahalliy e'lonlar
- `/api/emergency/` - Favqulodda xizmatlar

## Admin Panel

Admin panelga kirish uchun:
- URL: `http://localhost:8000/admin/`
- Superuser ma'lumotlari bilan kirish

## Loyiha tuzilishi

```
raaqamli_tuproqqala/
├── core/                    # Asosiy modul
├── food_services/          # Ovqatlanish xizmatlari
├── beauty_salons/          # Go'zallik salonlari
├── medical_clinics/        # Tibbiy klinikalar
├── home_services/          # Uyga chaqirish xizmatlari
├── transport_services/     # Transport xizmatlari
├── cleaning_services/      # Tozalash xizmatlari
├── social_assistance/      # Ijtimoiy yordam
├── announcements/          # Mahalliy e'lonlar
├── emergency_services/     # Favqulodda xizmatlar
├── templates/              # HTML shablonlar
└── static/                 # Statik fayllar
```

## Rivojlantirish

Loyihani rivojlantirish uchun:

1. Yangi modul qo'shish
2. API endpoint'lar yaratish
3. Frontend interfeys yaratish
4. Test yozish

## Muallif

Raqamli Tuproqqal'a jamoasi
