from django.urls import path
from .views import DetalleComputadoraView, ListaImpresorasView, DetalleImpresoraView, AgregarImpresoraView
from .views import ListaComputadorasView, AgregarComputadoraView
from . import views

app_name = 'inventario'

urlpatterns = [
    path('', views.ListaComputadorasView.as_view(), name='lista_equipos'),

    path('computadoras/', views.ListaComputadorasView.as_view(), name='lista_computadoras'),
    path('computadoras/<int:pk>/', views.DetalleComputadoraView.as_view(), name='detalle_computadora'),
    path('computadoras/agregar/', views.AgregarComputadoraView.as_view(), name='agregar_computadora'),

    path('impresoras/', views.ListaImpresorasView.as_view(), name='lista_impresoras'),
    path('impresoras/agregar/', views.AgregarImpresoraView.as_view(), name='agregar_impresora'),
]