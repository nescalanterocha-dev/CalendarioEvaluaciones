from django import forms
from .models import Evaluacion

class EvaluacionForm(forms.ModelForm):
    class Meta:
        model = Evaluacion
        fields = [
            'id_curso',
            'id_tipo_evaluacion',
            'nombre_evaluacion',
            'num_evaluacion',
            'fecha',
            'descripcion',
        ]
        widgets = {
            'fecha': forms.DateInput(attrs={'type': 'date'}),
        }
