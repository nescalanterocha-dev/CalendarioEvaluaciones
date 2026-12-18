from django.urls import path
from . import views
from .views import EvaluacionCreateView

app_name = 'calendario'

urlpatterns = [
    path('evaluacion/create/', EvaluacionCreateView.as_view(), name='evaluacion_create'),
    path('evaluaciones/', views.lista_evaluaciones, name='lista'),
    path('', views.lista_evaluaciones, name='calendario'),
]