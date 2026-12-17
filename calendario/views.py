from django.urls import reverse_lazy
from django.views.generic import CreateView
from calendario.models import Evaluacion

class EvaluacionCreateView(CreateView):
    model = Evaluacion
    fields = ['id_curso', 'id_estudiante', 'tipo_evaluacion', 'num_evaluacion', 'fecha', 'descripcion']
    template_name = 'calendario/crearEvaluacion.html'
    success_url = reverse_lazy('calendario:evaluacion_create')
