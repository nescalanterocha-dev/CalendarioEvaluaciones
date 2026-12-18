from django.urls import path
from . import views
from .views import (
    EvaluacionUpdateView,
    EvaluacionDeleteView,
)

app_name = 'calendario'

urlpatterns = [
    path('', views.inicio_prueba, name='calendario'),
    path('evaluacion/<int:pk>/editar/', EvaluacionUpdateView.as_view(), name='editar_evaluacion'),
    path('evaluacion/<int:pk>/eliminar/', EvaluacionDeleteView.as_view(), name='eliminar_evaluacion'),
]
