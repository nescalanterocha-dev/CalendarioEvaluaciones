from django.urls import path
from . import views
from .views import (
    EvaluacionCreateView,
    EvaluacionUpdateView,
    EvaluacionDeleteView,
)

app_name = 'calendario'

urlpatterns = [
    path('', views.inicio_prueba, name='calendario'),
    path('evaluacion/create/', EvaluacionCreateView.as_view(), name='evaluacion_create'),
    path('evaluacion/<int:pk>/editar/', EvaluacionUpdateView.as_view(), name='editar_evaluacion'),
    path('evaluacion/<int:pk>/eliminar/', EvaluacionDeleteView.as_view(), name='eliminar_evaluacion'),
]
