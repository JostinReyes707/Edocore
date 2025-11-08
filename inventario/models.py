from django.db import models

# Create your models here.

class Equipo(models.Model):
    codigo = models.CharField(max_length=50, unique=True)
    marca = models.CharField(max_length=100)
    modelo = models.CharField(max_length=100)
    disponible = models.BooleanField(default=True)

    class Meta:
        abstract = True

    def asignar(self):
        if not self.disponible:
            raise ValueError('El equipo ya está asignado.')
        self.disponible = False
        self.save()

    def liberar(self):
        self.disponible = True
        self.save()

    def descripcion(self):
        return f"{self.marca} {self.modelo}"
    def __str__(self):
        return self.descripcion()
class Computadora(models.Model):
    codigo = models.CharField(max_length=50, unique=True)
    marca = models.CharField(max_length=100)
    modelo = models.CharField(max_length=100)
    memoria_ram = models.CharField(max_length=50, blank=True, help_text="Ej: 16GB DDR4") 
    disco_duro = models.CharField(max_length=50, blank=True, help_text="Ej: 512GB SSD") 
    procesador = models.CharField(max_length=100, blank=True, help_text="Ej: Intel i7 12th Gen") 
    disponible = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.marca} {self.modelo} ({self.codigo})"
    
class Impresora(models.Model):
    codigo = models.CharField(max_length=50, unique=True)  # Código único
    marca = models.CharField(max_length=100)  # e.g., HP, Epson
    modelo = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)
    disponible = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.marca} {self.modelo} - {self.codigo}"
    