from django.contrib.auth.views import LoginView
from django.views.generic import ListView, CreateView
from .models import Estudiante, Asignatura, Inscripcion
from .forms import InscripcionForm
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Estudiante
from django.views import View
from .forms import AsignaturaForm

class ListaEstudiantesView(ListView):
    model = Estudiante
    template_name = 'gestion_academica/lista_estudiantes.html'
    context_object_name = 'estudiantes'

class ListaAsignaturasView(ListView):
    model = Asignatura
    template_name = 'gestion_academica/lista_asignaturas.html'
    context_object_name = 'asignaturas'

class CustomLoginView(LoginView):
    template_name = 'gestion_academica/login.html'
    
class InscribirEstudianteView(CreateView):
    model = Inscripcion
    form_class = InscripcionForm
    template_name = 'gestion_academica/inscribir_estudiante.html' 
    success_url = '/gestion_academica/estudiantes/'
    
class InscribirEstudianteView(View):
    def get(self, request):
        form = InscripcionForm()
        return render(request, 'gestion_academica/inscribir_estudiante.html', {'form': form})

    def post(self, request):
        form = InscripcionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_estudiantes')
        return render(request, 'gestion_academica/inscribir_estudiante.html', {'form': form})
    
def agregar_estudiante(request):
    if request.method == 'POST':
        try:
            matricula = request.POST.get('matricula')
            nombre = request.POST.get('nombre')
            apellido = request.POST.get('apellido')
            email = request.POST.get('email')
            
            if not all([matricula, nombre, apellido, email]):
                messages.error(request, 'Todos los campos marcados con * son obligatorios')
                return render(request, 'gestion_academica/agregar_estudiante.html')
            
            if Estudiante.objects.filter(matricula=matricula).exists():
                messages.error(request, 'Ya existe un estudiante con esta matrícula')
                return render(request, 'gestion_academica/agregar_estudiante.html')
            
            estudiante = Estudiante(
                matricula=matricula,
                nombre=nombre,
                apellido=apellido,
                email=email,
            )
            estudiante.save()
            
            messages.success(request, f'Estudiante {nombre} {apellido} agregado exitosamente')
            return redirect('gestion_academica:lista_estudiantes')
            
        except Exception as e:
            messages.error(request, f'Error al agregar estudiante: {str(e)}')
    
    return render(request, 'gestion_academica/agregar_estudiante.html')

# Dentro de tu views.py

def lista_asignaturas(request):
    asignaturas = Asignatura.objects.all()
    return render(request, 'gestion_academica/lista_asignaturas.html', {
        'asignaturas': asignaturas
    })

def agregar_asignatura(request):
    if request.method == "POST":
        form = AsignaturaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('gestion_academica:lista_asignaturas')
    else:
        form = AsignaturaForm()

    return render(request, 'gestion_academica/agregar_asignatura.html', {'form': form})