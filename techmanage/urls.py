"""
URL configuration for techmanage project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from gestion_academica.views import CustomLoginView
from django.views.generic import TemplateView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls', namespace='core')),
    path('inventario/', include('inventario.urls', namespace='inventario')),
    path('soporte/', include('soporte.urls', namespace='soporte')), 
    path('biblioteca/', include('biblioteca.urls')),
    path('gestion_academica/', include('gestion_academica.urls')),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('', TemplateView.as_view(template_name='home.html'), name='home'),
    # En el urls.py principal del proyecto
    # ... otras rutas
    path('gestion_academica/', include('gestion_academica.urls')),
    # Con esta línea, todos los patrones definidos enSS
    # gestion_academica/urls.py serán accesibles.
]


