from django.db import models

class Estudiante(models.Model):
    id_estudiante = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)
    correo = models.EmailField()
    contrasena = models.TextField()

    def __str__(self):
        return f"{self.nombre}"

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
    tipo_evaluacion = models.TextField()
    num_evaluacion = models.IntegerField()
    fecha = models.DateField()
    descripcion = models.TextField(blank=True, null=True)


    def __str__(self):
        return f"fecha: {self.fecha} - Tipo: {self.tipo_evaluacion} - Número: {self.num_evaluacion} - Curso: {self.id_curso.nombre_curso} - Estudiante: {self.id_estudiante.nombre}"