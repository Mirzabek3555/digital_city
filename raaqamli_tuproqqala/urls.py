"""
URL configuration for raaqamli_tuproqqala project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('allauth.urls')),
    path('api/', include('core.urls')),
    path('api/food/', include('food_services.urls')),
    path('api/beauty/', include('beauty_salons.urls')),
    path('api/medical/', include('medical_clinics.urls')),
    path('api/home/', include('home_services.urls')),
    path('api/transport/', include('transport_services.urls')),
    path('api/cleaning/', include('cleaning_services.urls')),
    path('api/social/', include('social_assistance.urls')),
    path('api/announcements/', include('announcements.urls')),
    path('api/emergency/', include('emergency_services.urls')),
    path('', include('core.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
