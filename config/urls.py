from django.contrib import admin
from django.urls import path
from app_taller.views import inicio

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', inicio, name='inicio'),
]

# Gestor de tareas
from django.urls import include as tareas_include, path as tareas_path
urlpatterns += [tareas_path('tareas/', tareas_include('app_taller.tareas_urls'))]
