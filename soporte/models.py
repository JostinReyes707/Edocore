from django.db import models
from inventario.models import Computadora, Impresora
from django.contrib.auth.models import User

class TicketSoporte(models.Model):
    equipo_content_type = models.CharField(max_length=50)
    equipo_id = models.PositiveIntegerField()
    titulo = models.CharField(max_length=200, default="Sin título")  # Nuevo campo
    descripcion_falla = models.TextField()
    fecha_reporte = models.DateTimeField(auto_now_add=True)
    atendido = models.BooleanField(default=False)
    asignado_a = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)  # Nuevo campo

    def __str__(self):
        return f"Ticket #{self.id} - {self.titulo}"

    def resolver(self):
        self.atendido = True
        self.save()