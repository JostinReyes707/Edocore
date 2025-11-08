from django.urls import path
from .views import ListaLibrosView, ListaEstudiantesView, AgregarLibroView, AgregarEstudianteView, prestar_libro, devolver_libro, tomar_libro
from . import views

app_name = 'biblioteca'

urlpatterns = [
    # CAMBIA ESTA LÍNEA:
    path('', views.ListaLibrosView.as_view(), name='lista_libros'),  # ← Usa la clase
    
    path('agregar/', views.AgregarLibroView.as_view(), name='agregar_libro'),
    path('estudiantes/', views.ListaEstudiantesView.as_view(), name='lista_estudiantes'),
    path('agregar-estudiante/', views.AgregarEstudianteView.as_view(), name='agregar_estudiante'),
    path('prestar/', views.prestar_libro, name='prestar_libro'),
    path('devolver/<int:pk>/', views.devolver_libro, name='devolver_libro'),
    path('tomar/<int:pk>/', views.tomar_libro, name='tomar_libro'),
]