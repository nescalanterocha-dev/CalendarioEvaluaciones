from django.urls import path
from . import views
from .views import EvaluacionCreateView
from .views import (
    editar_evaluacion,
    borrar_evaluacion,
)
app_name = 'calendario'

urlpatterns = [
    path('evaluacion/create/', EvaluacionCreateView.as_view(), name='evaluacion_create'),
    path('evaluaciones/', views.lista_evaluaciones, name='lista'),
    path('', views.lista_evaluaciones, name='calendario'),
    path('evaluacion/<int:pk>/editar/', editar_evaluacion.as_view(), name='editar_evaluacion'),
    path('evaluacion/<int:pk>/eliminar/', borrar_evaluacion.as_view(), name='borrar_evaluacion'),
]