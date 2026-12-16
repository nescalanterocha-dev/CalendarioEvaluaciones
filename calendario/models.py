from django.db import models

class Estudiante(models.Model):
    id_estudiante = models.AutoField(primary_key=True)
    nombre = models.CharField()
    correo = models.EmailField()
    contrasena = models.TextField()

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

class Curso(models.Model):
    id_curso = models.AutoField(primary_key=True)
    nombre_curso = models.TextField()
    codigo_curso = models.TextField()
    ano_curso = models.IntegerField()

    def __str__(self):
        return self.nombre_curso

class Evaluacion(models.Model):
    id_evaluacion = models.AutoField(primary_key=True)
    id_curso = models.ForeignKey(Curso, on_delete=models.CASCADE)
    id_estudiante = models.ForeignKey(Estudiante, on_delete=models.CASCADE)
    id_tipo_evaluacion = models.TextField()
    nombre_evaluacion = models.TextField()
    num_evaluacion = models.IntegerField()
    fecha = models.DateField()
    descripcion = models.TextField()

    def __str__(self):
        return self.nombre_evaluacion