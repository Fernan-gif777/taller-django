from django.urls import path
from . import tareas_views

app_name = 'gestor_tareas'
urlpatterns = [
    path('', tareas_views.lista, name='lista'),
    path('<int:pk>/editar/', tareas_views.editar, name='editar'),
    path('<int:pk>/completar/', tareas_views.completar, name='completar'),
    path('<int:pk>/eliminar/', tareas_views.eliminar, name='eliminar'),
]
