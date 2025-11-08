from django import forms
from .models import Impresora, Computadora

class ImpresoraForm(forms.ModelForm):
    class Meta:
        model = Impresora
        fields = ['codigo', 'marca', 'modelo', 'descripcion', 'disponible']
        
class ComputadoraForm(forms.ModelForm):
    class Meta:
        model = Computadora
        fields = ['codigo', 'marca', 'modelo', 'memoria_ram', 'disco_duro', 'procesador', 'disponible']