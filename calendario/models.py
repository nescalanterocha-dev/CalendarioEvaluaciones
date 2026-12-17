from django.db import models

class Estudiante(models.Model):
    id_estudiante = models.AutoField(primary_key=True) #autofield es clave autoincremental
    nombre = models.CharField(max_length=100)
    correo = models.EmailField()
    contrasena = models.CharField(max_length=100)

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
    id_estudiante = models.ForeignKey(Estudiante, on_delete=models.CASCADE)
    tipo_evaluacion = models.CharField(
        max_length=20,
        choices=TipoEvaluacion.choices,
        default=TipoEvaluacion.PRUEBA,
    )
    nombre_evaluacion = models.CharField(max_length=100)
    num_evaluacion = models.IntegerField()
    fecha = models.DateField()
    descripcion = models.CharField(max_length=200)

    def __str__(self):
        return self.nombre_evaluacion