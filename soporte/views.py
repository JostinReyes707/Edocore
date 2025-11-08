from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView
from .models import TicketSoporte

# Create your views here.

class ListaTicketsView(ListView):
    model = TicketSoporte
    template_name = 'soporte/lista_tickets.html'

class DetalleTicketView(DetailView):
    model = TicketSoporte
    template_name = 'soporte/detalle_ticket.html'
    context_object_name = 'ticket'