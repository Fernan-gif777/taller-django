from django.contrib import admin

# Register your models here.

# Gestor de tareas
from django.contrib import admin as tareas_admin
from .models import Tarea

@tareas_admin.register(Tarea)
class TareaAdmin(tareas_admin.ModelAdmin):
    list_display = ('titulo', 'propietario', 'completada', 'creada')
    list_filter = ('completada',)
    search_fields = ('titulo', 'descripcion', 'propietario__username')
