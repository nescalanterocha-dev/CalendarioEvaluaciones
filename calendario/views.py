from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from .models import Estudiante, Curso, Evaluacion
#Lo siguiente sirve para crear una vista basada en clases para listar los estudiantes
class ListarEstudiantesView(ListView):
    model = Estudiante
    template_name = 'calendario/listar_estudiantes.html'
    context_object_name = 'estudiantes' 

# Y crear evaluacion view sirve para crear una vista basada en clases para crear evaluaciones, buscamos que el usuario introduzca 
# los datos de la evaluacion y luego se guarden en la base de datos, los que debe ingresar son: nombre curso, numero evaluacion, fecha y tipo.
# El nombre del estudiante se debe de colocar automáticamente, ya que el estudiante es el que esta logueado en el sistema, por lo que se debe de obtener el nombre del estudiante a partir del usuario logueado.
class CrearEvaluacionView(CreateView):
    model = Evaluacion
    fields = ['id_curso', 'id_estudiante', 'tipo_evaluacion', 'num_evaluacion', 'fecha']
    template_name = 'calendario/crear_evaluacion.html'
    success_url = reverse_lazy('listar_evaluaciones')

