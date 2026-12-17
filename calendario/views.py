from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from .models import Evaluacion
from django.urls import reverse_lazy
from django.views.generic import CreateView
from django.contrib.auth.mixins import LoginRequiredMixin

def inicio_prueba(request):
    return render(request, 'calendario/inicio_prueba.html')


class EvaluacionCreateView(LoginRequiredMixin, CreateView):
    model = Evaluacion
    fields = ['id_curso', 'id_estudiante', 'tipo_evaluacion', 'num_evaluacion', 'fecha', 'descripcion']
    template_name = 'calendario/crearEvaluacion.html'
    success_url = reverse_lazy('calendario:evaluacion_create')
