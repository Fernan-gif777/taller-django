from django.contrib.admin.views.decorators import staff_member_required
from django.forms import ModelForm, Textarea
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST, require_http_methods
from .models import Tarea

class TareaForm(ModelForm):
    class Meta:
        model = Tarea
        fields = ('titulo', 'descripcion', 'completada')
        labels = {'titulo': 'Título', 'descripcion': 'Descripción', 'completada': 'Completada'}
        widgets = {'descripcion': Textarea(attrs={'rows': 3})}

@staff_member_required
@require_http_methods(['GET', 'POST'])
def lista(request):
    tareas = Tarea.objects.filter(propietario=request.user)
    form = TareaForm(request.POST if request.method == 'POST' else None)
    if request.method == 'POST' and form.is_valid():
        tarea = form.save(commit=False)
        tarea.propietario = request.user
        tarea.save()
        return redirect('gestor_tareas:lista')
    return render(request, 'app_taller/gestor_tareas.html', {
        'form': form, 'tareas': tareas, 'total': tareas.count(),
        'pendientes': tareas.filter(completada=False).count(),
        'completadas': tareas.filter(completada=True).count(),
    })

@staff_member_required
@require_http_methods(['GET', 'POST'])
def editar(request, pk):
    tarea = get_object_or_404(Tarea, pk=pk, propietario=request.user)
    form = TareaForm(request.POST if request.method == 'POST' else None, instance=tarea)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('gestor_tareas:lista')
    return render(request, 'app_taller/gestor_tareas.html', {'form': form, 'editando': tarea})

@staff_member_required
@require_POST
def completar(request, pk):
    tarea = get_object_or_404(Tarea, pk=pk, propietario=request.user)
    tarea.completada = not tarea.completada
    tarea.save(update_fields=['completada'])
    return redirect('gestor_tareas:lista')

@staff_member_required
@require_POST
def eliminar(request, pk):
    tarea = get_object_or_404(Tarea, pk=pk, propietario=request.user)
    tarea.delete()
    return redirect('gestor_tareas:lista')
