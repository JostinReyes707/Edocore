from django.contrib import admin
from .models import Docente, Estudiante, Asignatura, Inscripcion

admin.site.register(Docente)
admin.site.register(Estudiante)
admin.site.register(Asignatura)
admin.site.register(Inscripcion)