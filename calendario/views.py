import calendar
from datetime import date

from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView, UpdateView, DeleteView

from .models import Curso, Evaluacion, Estudiante


def inicio_prueba(request):
    return render(request, "calendario/inicio_prueba.html")


class EvaluacionCreateView(LoginRequiredMixin, CreateView):
    model = Evaluacion
    fields = [
        "id_curso",
        "tipo_evaluacion",
        "nombre_evaluacion",
        "num_evaluacion",
        "fecha",
        "descripcion",
    ]
    template_name = "calendario/crearEvaluacion.html"
    success_url = reverse_lazy("calendario:calendario")
    def form_valid(self, form):
        form.instance.autor = self.request.user.estudiante
        return super().form_valid(form)


class editar_evaluacion(LoginRequiredMixin, UpdateView):
    model = Evaluacion
    fields = [
        "id_curso",
        "tipo_evaluacion",
        "nombre_evaluacion",
        "num_evaluacion",
        "fecha",
        "descripcion",
    ]
    template_name = "calendario/evaluacion_editar.html"
    success_url = reverse_lazy("calendario:calendario")


class borrar_evaluacion(LoginRequiredMixin, DeleteView):
    model = Evaluacion
    template_name = "calendario/confirmar_eliminar.html"
    success_url = reverse_lazy("calendario:calendario")


def lista_evaluaciones(request):
    hoy = date.today()

    # 1. Leer mes, año y curso desde la URL (?anio=2026&mes=12&curso=1)
    anio = int(request.GET.get("anio", hoy.year))
    mes = int(request.GET.get("mes", hoy.month))
    curso_id = request.GET.get("curso", "")

    # 2. Calcular mes anterior y siguiente
    if mes == 1:
        mes_anterior, anio_anterior = 12, anio - 1
    else:
        mes_anterior, anio_anterior = mes - 1, anio

    if mes == 12:
        mes_siguiente, anio_siguiente = 1, anio + 1
    else:
        mes_siguiente, anio_siguiente = mes + 1, anio

    # 3. Traer solo las evaluaciones de ese mes y año
    evaluaciones = Evaluacion.objects.filter(
        fecha__year=anio,
        fecha__month=mes,
    )

    # Si el usuario eligió un curso, filtramos también por ese curso
    if curso_id:
        evaluaciones = evaluaciones.filter(id_curso_id=curso_id)

    # 4. Agrupar por día
    por_dia = {}
    for ev in evaluaciones:
        dia = ev.fecha.day
        if dia not in por_dia:
            por_dia[dia] = []
        por_dia[dia].append(ev)

    # 5. Generar las semanas del mes
    cal = calendar.Calendar(firstweekday=0)
    semanas = []
    for semana in cal.monthdayscalendar(anio, mes):
        fila = []
        for dia in semana:
            fila.append({
                "dia": dia,
                "evaluaciones": por_dia.get(dia, []),
            })
        semanas.append(fila)

    # 6. Traer todos los cursos para el menú desplegable
    cursos = Curso.objects.all().order_by("codigo_curso")

    return render(request, "calendario/evaluaciones_lista.html", {
        "anio": anio,
        "mes": mes,
        "semanas": semanas,
        "anio_anterior": anio_anterior,
        "mes_anterior": mes_anterior,
        "anio_siguiente": anio_siguiente,
        "mes_siguiente": mes_siguiente,
        "cursos": cursos,
        "curso_id": curso_id,
    })
