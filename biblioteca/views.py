from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, CreateView
from .models import Libro, Estudiante, Prestamo
from .forms import LibroForm, EstudianteForm, PrestamoForm
from django.urls import reverse_lazy

class ListaLibrosView(ListView):
    model = Libro
    template_name = 'biblioteca/lista_libros.html'
    context_object_name = 'libros'

class ListaEstudiantesView(ListView):
    model = Estudiante
    template_name = 'biblioteca/lista_estudiantes.html'
    context_object_name = 'estudiantes'

class AgregarLibroView(CreateView):
    model = Libro
    form_class = LibroForm
    template_name = 'biblioteca/agregar_libro.html'
    success_url = reverse_lazy('biblioteca:lista_libros')

class AgregarEstudianteView(CreateView):
    model = Estudiante
    form_class = EstudianteForm
    template_name = 'biblioteca/agregar_estudiante.html'
    success_url = '/biblioteca/estudiantes/'

def prestar_libro(request):
    if request.method == 'POST':
        form = PrestamoForm(request.POST)
        if form.is_valid():
            prestamo = form.save()
            prestamo.libro.disponible = False
            prestamo.libro.save()
            return redirect('biblioteca:lista_libros')
    else:
        form = PrestamoForm()
    return render(request, 'biblioteca/prestar_libro.html', {'form': form})

def devolver_libro(request, pk):
    prestamo = get_object_or_404(Prestamo, pk=pk)
    prestamo.devuelto = True
    prestamo.libro.disponible = True
    prestamo.libro.save()
    prestamo.save()
    return redirect('biblioteca:lista_libros')

def tomar_libro(request, pk):
    libro = get_object_or_404(Libro, pk=pk)
    if libro.disponible:
        libro.disponible = False
        libro.save()
    return redirect('biblioteca:lista_libros')

