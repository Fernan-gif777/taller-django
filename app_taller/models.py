from django.db import models

# Create your models here.

# Gestor de tareas
from django.conf import settings as tareas_settings
from django.db import models as tareas_models

class Tarea(tareas_models.Model):
    propietario = tareas_models.ForeignKey(tareas_settings.AUTH_USER_MODEL, on_delete=tareas_models.CASCADE)
    titulo = tareas_models.CharField(max_length=150)
    descripcion = tareas_models.TextField(blank=True)
    completada = tareas_models.BooleanField(default=False)
    creada = tareas_models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['completada', '-creada']
        verbose_name = 'Tarea'
        verbose_name_plural = 'Tareas'

    def __str__(self):
        return self.titulo
