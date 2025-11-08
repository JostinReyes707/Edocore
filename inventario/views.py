from django.views.generic import ListView, DetailView, CreateView
from .models import Computadora, Impresora
from .forms import ImpresoraForm, ComputadoraForm
from django.urls import reverse_lazy

# Create your views here.

class ListaComputadorasView(ListView):
    
    model = Computadora
    template_name = 'inventario/lista_equipos.html'

class DetalleComputadoraView(DetailView):
    model = Computadora
    template_name = 'inventario/detalle_equipo.html'
    
class DetalleImpresoraView(DetailView):
    model = Impresora
    template_name = 'inventario/detalle_equipo.html'
    
class ListaImpresorasView(ListView):
    model = Impresora
    template_name = 'inventario/lista_impresoras.html'  
    context_object_name = 'impresoras'
    
class AgregarImpresoraView(CreateView):
    model = Impresora
    form_class = ImpresoraForm
    template_name = 'inventario/agregar_impresora.html' 
    success_url = reverse_lazy('inventario:lista_impresoras')
    
class AgregarComputadoraView(CreateView):
    model = Computadora
    form_class = ComputadoraForm
    template_name = 'inventario/agregar_computadora.html'  
    success_url = reverse_lazy('inventario:lista_computadoras')