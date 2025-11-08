from django.urls import path
from .views import ListaAsignaturasView, InscribirEstudianteView, CustomLoginView
from . import views


app_name = 'gestion_academica'

urlpatterns = [
    path('agregar/', views.agregar_estudiante, name='agregar_estudiante'),
    path('estudiantes/', views.ListaEstudiantesView.as_view(), name='lista_estudiantes'),
    path('asignaturas/', ListaAsignaturasView.as_view(), name='lista_asignaturas'),
    path('inscribir_estudiante/', InscribirEstudianteView.as_view(), name='inscribir_estudiante'),    
    path('login/', CustomLoginView.as_view(), name='login'),
    
    # Ruta para agregar una nueva asignatura
    path('asignaturas/', views.lista_asignaturas, name='lista_asignaturas'),
path('asignaturas/agregar/', views.agregar_asignatura, name='agregar_asignatura'),
]

