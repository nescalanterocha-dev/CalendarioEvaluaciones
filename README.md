# Calendario de evaluaciones

## 1. Presentación
nombre del proyecto, integrantes, usuarios de GitHub, descripción de la solución y supuestos adoptados.
### Datos del equipo
* **Asignatura:** Computación III (IMA-225) — Universidad Católica del Maule
* **Nombre del proyecto:** Calendario de Evaluaciones para Ingeniería
* **Integrantes y usuarios de GitHub:**
  * Nelson Escalante — `@nescalanterocha-dev`
  * Cristóbal Contreras — `@cristobalrcbravo18-star`
  * Benjamín Herrera — `@Benja-math`
  * Sergio García — `@sergiorexg`
  * Camilo Stuardo — `@camilo191`
  * Moisés Bravo — `@Kabrochico`

### Descripción de la solución
  Calendario academico es una página web, con cuentas individuales, que muestra de forma de agenda aquellas cuentas registradas en la página, las evaluciones dentro del año en la carrera de IMA, donde los estudiantes de ésta podrán subir las fechas de evaluaciones con o sin descripcion de la misma, las cuales todos podrán revisar y solo el autor podrá editar o borrar.

### Supuestos adoptados
  * Los tipos de evaluaciones son solo "Prueba", "Taller", "Tarea", "Presentación", "Control", "Práctica".

## 2. Diseño de datos
modelo entidad–relación con cardinalidades y modelo relacional con claves y restricciones.


### Diagrama Entidad-Relacion
<img src="imagenes/modelo_entidad_relacion.png" alt="Diagrama entidad relación" width="700">

### Modelo Relacional
<img src="imagenes/modelo_relacional.png" alt="Diagrama entidad relación" width="700">

#### Detalle de tablas, claves y reglas
1. **Estudiante**
  * **Clave primaria:** `id_estudiante`
  * **Obligatorios y únicos:** `nombre_estudiante` (único y obligatorio), `correo_estudiante` (único y obligatorio), `constraseña_estudiante` (obligatorio)

2. **Curso:**
  * **Clave primaria:** `id_curso`
  * **Obligatorios y únicos:** `nombre_curso` (único y obligatorio), `codigo_curso` (único y obligatorio), `año_curso` (obligatorio)

3. **Evaluación:**
  * **Clave primaria:** `id_evaluación`
  * **Obligatorios y únicos:** `tipo_evaluación` (obligatorio), `num_evaluación` (obligatorio), `fecha_evaluación` (obligatorio)
  * **Claves foráneas:** 
    * `id_curso` apunta a `Curso(id_curso)` (obligatoria; si se elimina un curso, sus evaluaciones correspondientes se eliminan también)
    * `id_estudiante` apunta a `Estudiante(id_estudiante)` (obligatoria; conecta cada evaluación con su debido autor)
  * **Restricción adicional** `num_evaluación >= 1` y `tipo_evaluación` solo se podrá elegir de una lista de tipos de evaluaciones dada (`tipo_evaluación in {Prueba,Laboratorio,Taller}`)


## 3. Plan de trabajo
tabla de módulos, responsables, funcionalidades, dependencias y criterios de término;
e interfaces acordadas entre módulos.

| Módulo | Responsables | Funcionalidad y requisitos | Dependencias | Criterio de término |
| --- | --- | --- | --- | --- |
| Acceso de Estudiantes | Cristóbal Contreras - Moisés Bravo | Permitir el inicio y cierre de sesión mediante cuentas individuales | Sin dependencias | ??? |
| ??? | Benjamín Herrera - Sergio García | Mostrar las evaluaciones publicadas por todos los estudiantes, con su fecha, curso, tipo y número. | Sin dependencias  | ??? |
| Publicación | Nelson Escalante - Camilo Stuardo | Permitir que un estudiante autenticado registre una evaluación. Son obligatorios el curso, la fecha, el tipo y un número entero positivo. Cada evaluación se asocia a un solo curso. | Acceso de Estudiantes | ??? |

## 4. Instalación y ejecución

### Se requiere
- Python 3.10+
- Git

### Pasos de Instalación
```bash
# 4.1. Descargar una copia del repositorio (clonar)
git clone https://github.com/nescalanterocha-dev/CalendarioEvaluaciones.git
cd CalendarioEvaluaciones

# 4.2. Crear y activar el entorno virtual
python -m venv venv
# Linux/macOS: source venv/bin/activate
# Windows: venv\Scripts\activate

# 4.3. Instalar django
pip install django

# 4.4. Migraciones
python manage.py migrate

# 4.5. Creación de admin
python manage.py createsuperuser

# 4.6. Iniciar servidor
python manage.py runserver
```
## 5. Verificaciones y estado final
resultados de las pruebas de aceptación, evidencias o enlaces a ellas,
funcionalidades completadas y aspectos pendientes, si los hubiera.

## 6. Aportes por pareja
una subsección por estudiante con sus módulos, enlaces a ramas y commits o
pull requests, evidencia de integración en main, verificaciones y una decisión técnica justificada.

### Nelson Escalante (@nescalanterocha-dev) y Camilo Stuardo (@camilo191)
test
### Cristóbal Contreras (@cristobalrcbravo18-star) y Moisés Bravo (@Kabrochico)
test
### Benjamín Herrera (@Benja-math) y Sergio García (@sergiorexg)
test
test
test
