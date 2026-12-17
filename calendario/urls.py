from django.urls import path
from . import views

app_name = "calendario"

urlpatterns = [
    path("", views.lista_evaluaciones, name="lista"),
]