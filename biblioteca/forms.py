from django import forms
from .models import Libro, Estudiante, Prestamo

class LibroForm(forms.ModelForm):
    class Meta:
        model = Libro
        fields = ['titulo', 'autor', 'codigo', 'disponible']
        widgets = {
            'titulo': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-green-500 focus:border-transparent',
                'placeholder': 'Ej: El principito'
            }),
            'autor': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-green-500 focus:border-transparent',
                'placeholder': 'Ej: Antoine de Saint-Exupéry'
            }),
            'codigo': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-green-500 focus:border-transparent',
                'placeholder': 'Ej: LIB-001'
            }),
            'disponible': forms.CheckboxInput(attrs={
                'class': 'w-5 h-5 text-green-600 rounded focus:ring-green-500'
            }),
        }
        labels = {
            'titulo': 'Título',
            'autor': 'Autor',
            'codigo': 'Código',
            'disponible': 'Disponible para préstamo'
        }
class EstudianteForm(forms.ModelForm):
    class Meta:
        model = Estudiante
        fields = '__all__'

class PrestamoForm(forms.ModelForm):
    class Meta:
        model = Prestamo
        fields = '__all__'