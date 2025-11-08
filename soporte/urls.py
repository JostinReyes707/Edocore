from django.urls import path
from .views import ListaTicketsView, DetalleTicketView

app_name = 'soporte' 

urlpatterns = [
    path('tickets/', ListaTicketsView.as_view(), name='lista_tickets'),
    path('tickets/<int:pk>/', DetalleTicketView.as_view(), name='detalle_ticket'),
]