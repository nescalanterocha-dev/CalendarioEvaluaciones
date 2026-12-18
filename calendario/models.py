from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator # para la restriccion de numero positivo

class Estudiante(models.Model):
    id_estudiante = models.AutoField(primary_key=True)
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="estudiante",
        null=True,
        blank=True,
    )
    nombre = models.CharField(max_length=100)
    correo = models.EmailField()

    def __str__(self):
        return self.nombre

class Curso(models.Model):
    id_curso = models.AutoField(primary_key=True)
    nombre_curso = models.CharField(max_length=100)
    codigo_curso = models.CharField(max_length=100) # codigo estilo IMA-222 y similar
    ano_curso = models.IntegerField()

    def __str__(self):
        return self.nombre_curso

class Evaluacion(models.Model):
    class TipoEvaluacion(models.TextChoices):
        PRUEBA = "prueba", "Prueba"
        LABORATORIO = "laboratorio", "Laboratorio"
        TAREA = "tarea", "Tarea"
        PROYECTO = "proyecto", "Proyecto"
        EXAMEN = "examen", "Examen"

    id_evaluacion = models.AutoField(primary_key=True)
    id_curso = models.ForeignKey(Curso, on_delete=models.CASCADE)
    tipo_evaluacion = models.CharField(
        max_length=20,
        choices=TipoEvaluacion.choices,
        default=TipoEvaluacion.PRUEBA,
    )
    nombre_evaluacion = models.CharField(max_length=100,null=False)
    num_evaluacion = models.IntegerField(
        validators=[
            MinValueValidator(
                1,
                message="El número debe ser estrictamente positivo (1 o mayor)."
            )
        ]
    )
    autor = models.ForeignKey(
        Estudiante,
        on_delete=models.PROTECT,
        related_name="evaluaciones",
        null=True,
        blank=True
    )
    class Meta:
        constraints=[
            models.CheckConstraint(
                condition=models.Q(num_evaluacion__gte=1),
                name="num_evaluacion_estrictamente_positivo",
            ),
        ]
    fecha = models.DateField(null=False)
    descripcion = models.CharField(max_length=200,blank=True)

    def __str__(self):
        return self.nombre_evaluacion