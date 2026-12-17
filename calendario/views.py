from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from .models import Evaluacion
from .forms import EvaluacionForm


def inicio_prueba(request):
    return render(request, 'calendario/inicio_prueba.html')


@login_required
def editar_evaluacion(request, pk):
    evaluacion = get_object_or_404(Evaluacion, pk=pk)

    # Verifica en el servidor que el usuario logueado sea el mismo estudiante autor
    if evaluacion.id_estudiante.correo != request.user.email:
        raise PermissionDenied("No tienes permiso para editar esta evaluación.")

    if request.method == 'POST':
        form = EvaluacionForm(request.POST, instance=evaluacion)
        if form.is_valid():
            form.save()
            return redirect('calendario')
    else:
        form = EvaluacionForm(instance=evaluacion)

    return render(request, 'calendario/editar_evaluacion.html', {
        'form': form,
        'evaluacion': evaluacion,
    })


@login_required
def eliminar_evaluacion(request, pk):
    evaluacion = get_object_or_404(Evaluacion, pk=pk)

    # Verifica en el servidor que el usuario logueado sea el mismo estudiante autor
    if evaluacion.id_estudiante.correo != request.user.email:
        raise PermissionDenied("No tienes permiso para eliminar esta evaluación.")

    if request.method == 'POST':
        evaluacion.delete()
        return redirect('calendario')

    return render(request, 'calendario/confirmar_eliminar.html', {
        'evaluacion': evaluacion,
    })
