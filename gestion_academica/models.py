from django.db import models
from django.shortcuts import render, redirect
from django.views import View
from django import forms

class Persona(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    email = models.EmailField()

    class Meta:
        abstract = True

class Docente(Persona):
    departamento = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

class Estudiante(Persona):
    matricula = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

class Asignatura(models.Model):
    nombre = models.CharField(max_length=100)
    codigo = models.CharField(max_length=10)
    descripcion = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.nombre} (Cód: {self.codigo})"

class AsignaturaForm(forms.ModelForm):
    class Meta:
        model = Asignatura
        fields = ['nombre', 'codigo', 'descripcion']
    
class AgregarAsignaturaView(View):
    def get(self, request):
        form = AsignaturaForm()
        return render(request, 'gestion_academica/agregar_asignatura.html', {'form': form})

    def post(self, request):
        form = AsignaturaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_estudiantes') 
        return render(request, 'gestion_academica/agregar_asignatura.html', {'form': form})

class Inscripcion(models.Model):
    estudiante = models.ForeignKey(Estudiante, on_delete=models.CASCADE)
    asignatura = models.ForeignKey(Asignatura, on_delete=models.CASCADE)
    fecha_inscripcion = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.estudiante} en {self.asignatura}"