from django.urls import path
from . import views
from .views import EvaluacionCreateView

app_name = 'calendario'

urlpatterns = [
    path('evaluacion/create/', EvaluacionCreateView.as_view(), name='evaluacion_create'),
    path('', views.inicio_prueba, name='calendario')
]
