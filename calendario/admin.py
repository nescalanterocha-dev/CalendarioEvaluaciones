from django.contrib import admin
from .models import Estudiante, Curso, Evaluacion


@admin.register(Estudiante)
class EstudianteAdmin(admin.ModelAdmin):
    list_display = ("nombre", "correo")
    search_fields = ("nombre", "correo")


@admin.register(Curso)
class CursoAdmin(admin.ModelAdmin):
    list_display = ("codigo_curso", "nombre_curso", "ano_curso")
    search_fields = ("codigo_curso", "nombre_curso")


@admin.register(Evaluacion)
class EvaluacionAdmin(admin.ModelAdmin):
    list_display = ("nombre_evaluacion", "id_curso", "tipo_evaluacion", "fecha","autor")
    search_fields = ("autor","nombre_evaluacion", "descripcion")