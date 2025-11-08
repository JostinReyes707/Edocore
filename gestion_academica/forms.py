from django import forms
from .models import Inscripcion, Estudiante, Asignatura

class InscripcionForm(forms.ModelForm):
    class Meta:
        model = Inscripcion
        fields = '__all__'
        
class EstudianteForm(forms.ModelForm):
    class Meta:
        model = Estudiante
        fields = ['matricula', 'nombre', 'apellido', 'email']
        widgets = {
            'matricula': forms.TextInput(attrs={'class': 'w-full px-4 py-2 border rounded-md', 'placeholder': 'Ej: MAT-001'}),
            'nombre': forms.TextInput(attrs={'class': 'w-full px-4 py-2 border rounded-md', 'placeholder': 'Nombre'}),
            'apellido': forms.TextInput(attrs={'class': 'w-full px-4 py-2 border rounded-md', 'placeholder': 'Apellido'}),
            'email': forms.EmailInput(attrs={'class': 'w-full px-4 py-2 border rounded-md', 'placeholder': 'email@ejemplo.com'}),
        }
        
class AsignaturaForm(forms.ModelForm):
    class Meta:
        model = Asignatura
        fields = ['codigo', 'nombre', 'descripcion']