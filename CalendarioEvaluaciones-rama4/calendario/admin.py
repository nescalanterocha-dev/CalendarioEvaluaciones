from django.contrib import admin
from .models import Estudiante, Curso, Evaluacion

@admin.register(Estudiante)
class EstudianteAdmin(admin.ModelAdmin):
    list_display = ('id_estudiante', 'nombre', 'correo')
    search_fields = ('nombre', 'correo')

@admin.register(Curso)
class CursoAdmin(admin.ModelAdmin):
    list_display = ('id_curso', 'codigo_curso', 'nombre_curso', 'ano_curso')
    search_fields = ('nombre_curso', 'codigo_curso')

@admin.register(Evaluacion)
class EvaluacionAdmin(admin.ModelAdmin):
    list_display = ('id_evaluacion', 'id_curso', 'tipo_evaluacion', 'num_evaluacion', 'fecha', 'id_estudiante')
    list_filter = ('id_curso', 'tipo_evaluacion', 'fecha')
