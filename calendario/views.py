from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from .models import Evaluacion



def inicio_prueba(request):
    return render(request, 'calendario/inicio_prueba.html')

