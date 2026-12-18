from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Evaluacion, Estudiante


def inicio_prueba(request):
    return render(request, 'calendario/inicio_prueba.html')



class editar_evaluacion(LoginRequiredMixin, UpdateView):
    model = Evaluacion
    fields = [
        "id_curso",
        "tipo_evaluacion",
        "num_evaluacion",
        "fecha",
        "descripcion",
    ]
    template_name = "calendario/evaluacion_editar.html"
    success_url = reverse_lazy("calendario:calendario")
    def get_queryset(self):
        return super().get_queryset().filter(id_curso_tipo_evaluacion_nombre_evaluacion_num_evaluacion_fecha_descripcion=self.request.user)


class borrar_evaluacion(LoginRequiredMixin, DeleteView):
    model = Evaluacion
    template_name = "calendario/confirmar_eliminar.html"
    success_url = reverse_lazy("calendario:calendario")

    def get_queryset(self):
        return super().get_queryset().filter(id_curso_tipo_evaluacion_nombre_evaluacion_num_evaluacion_fecha_descripcion=self.request.user)