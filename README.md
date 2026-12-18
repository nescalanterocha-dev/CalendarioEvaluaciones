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
* Los tipos de evaluaciones son solo "Prueba", "Taller", "Tarea", "Laboratorio", "Proyecto".
  
* Pueden haber múltiples evaluaciones iguales tanto el mismo día como en distintos.

* Las cuentas y asignaturas son creadas de antemano desde el panel de administrador.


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
| 1. Acceso de Estudiantes | Cristóbal Contreras - Moisés Bravo | Permitir el inicio y cierre de sesión mediante cuentas individuales | Sin dependencias | Se comprueba la creación de cuentas, el inicio y cierre de sesión |
| 2. Vista | Benjamín Herrera - Sergio García | Mostrar las evaluaciones publicadas por todos los estudiantes, con su fecha, curso, tipo y número. | Sin dependencias  | Se publican evaluaciones y estas se observan en el calendario en su fecha correspondiente, curso, tipo y número |
| 3. Publicación | Nelson Escalante - Camilo Stuardo | Permitir que un estudiante autenticado registre una evaluación. Son obligatorios el curso, la fecha, el tipo y un número entero positivo. Cada evaluación se asocia a un solo curso. | Acceso de Estudiantes | Verificación casos varios desde administrador |
| 4. Autoría | Nelson Escalante - Camilo Stuardo | Asociar automáticamente cada publicación al estudiante que la crea. El autor no debe elegirse ni modificarse desde el formulario. | Depende de acceso de estudiantes y publicación. | Verificación casos de prueba | 
| 5. Editar y eliminar | Cristóbal Contreras - Moisés Bravo | Permitir la edición y eliminación únicamente de parte del autor. La eliminación debe pedir confirmación. | Depende de acceso de estudiantes, publicación, vista y autoría. | Verificación de casos varios |


## 4. Instalación y ejecución

### Se requiere
- Python 3.10+
- Git

### Pasos de Instalación
```bash
# 4.1. Descargar una copia del repositorio (clonar)
git clone [https://github.com/nescalanterocha-dev/CalendarioEvaluaciones.git](https://github.com/nescalanterocha-dev/CalendarioEvaluaciones.git)
cd CalendarioEvaluaciones

# 4.2. Crear y activar el entorno virtual (Python 3.12)
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
# Windows (CMD): .\.venv\Scripts\activate.bat
# Linux/macOS: python3.12 -m venv .venv && source .venv/bin/activate

# 4.3. Con el entorno activo, instalar y verificar Django
python -m pip install "Django>=5.2,<5.3"
python -m django --version

# 4.4. Migraciones
python manage.py migrate

# 4.5. Creación de admin
python manage.py createsuperuser

# 4.6. Iniciar servidor
python manage.py runserver
```
### Datos de prueba

#### Cursos
| nombre curso | código curso | año |
| --- | --- | --- |
| EDO | IMA221 | 2 |
| Álgebra III | IMA222 | 2 |
| Física III | IMA223 | 2 |

#### Evaluaciones base (incluyen mismo día, distintos meses y distintos autores)
| Curso | Tipo | Número | Fecha | Autor | Descripción | Uso en pruebas |
| --- | --- | --- | --- | --- | --- | --- |
| EDO | Prueba | 1 | 2026-04-15 | `est_a` | EDO primer orden | PA1 / PA2 / PA4 (registro de datos, mismo día) |
| Álgebra III | Taller | 1 | 2026-04-15 | `est_b` | Espacios vectoriales | PA2 (mismo día, otro curso) |
| Física III | Laboratorio | 1 | 2026-04-22 | `est_a` | Óptica física | PA2 (filtro curso) |
| EDO | Tarea | 1 | 2026-05-04 | `est_a` | Guía 2 | PA2 (filtro mes mayo) |
| Álgebra III | Proyecto | 1 | 2026-05-18 | `est_b` | Entrega avance | PA2 / PA3 (editar/borrar `est_b`) |
## 5. Verificaciones y estado final

### 5.1 Resultados de las pruebas de aceptación (PA1–PA6)


**PA1**: Encargados de verificación: Nelson Escalante y Camilo Stuardo


| ID | Escenario | Resultado esperado | Resultado obtenido | Estado | Evidencia / Enlace |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **PA1** | Un estudiante inicia sesión y publica una evaluación con datos válidos. | Aparece en el calendario con curso, fecha, tipo y número correctos. | `est_a` inicia sesión y crea la primera evaluación de manera exitosa | Aprobado | [enlace](https://youtu.be/G7GbY7DQCsY) |
| **PA2** | Otro estudiante consulta la publicación y usa los filtros de mes y curso. | Muestra los registros correspondientes, incluyendo varias evaluaciones en una misma fecha. | `est_b` inicia sesión y ve las entradas hechas por `est_a` y `est_b` (precargadas de antemano). Los filtros funcionan correctamente | Aprobado| [enlace](https://youtu.be/YTP4Ptbl5IY) |
| **PA3** | El autor corrige su publicación y la elimina tras confirmar la operación. | Los cambios se reflejan en el calendario y en la base de datos. | `est_b` corrige su entrada hecha del proyecto 1 de Álgebra III, donde dicho cambio se ve reflejado de forma exitosa. Además, se logra borrar la entrada y esta desaparece del calendario. | Aprobado | [enlace](https://youtu.be/wTgY4RCUmgo) |
| **PA4** | El segundo estudiante intenta corregir o eliminar la publicación del primero (incluida URL directa). | La operación es bloqueada en el servidor y no se modifica ni elimina el registro. | `est_b` no puede acceder a los botones de edición y borrado en las publicaciones de `est_a`. Además, al intentar hacer estas acciones mediante el enlace, se arroja el error 403. | Aprobado| [enlace](https://youtu.be/amDzbsTpHUQ) |
| **PA5** | Usuario sin sesión intenta crear, corregir o eliminar; intento de manipular el campo 'autor'. | Se bloquea el acceso anónimo y la autoría real no se modifica mediante formulario ni petición manipulada. | Al entrar sin sesión abierta, se puede visualizar el calendario, pero no aparecen los botones de edición ni borrado. Además, probar estas acciones mediante el enlace arroja el error 403. | Aprobado | [enlace](https://youtu.be/ipRy0_9bgk8) |
| **PA6** | Formulario con campos obligatorios vacíos, fecha inválida o número no positivo. | Se rechaza con un mensaje comprensible y no guarda la evaluación. | `est_a` intenta crear una publicación con datos faltantes, los cuales el sitio le restringe realizar dicha publicación a menos que lo corriga. | Aprobado | [enlace](https://youtu.be/F2JAqvpbLkc)  |

### 5.2 Funcionalidades completadas
* [x] *[Ej.: Autenticación e inicio/cierre de sesión (RF1)]*
* [x] *[Completar con los módulos finalizados e integrados en 'main']*

### 5.3 Aspectos pendientes
* *Nombre del autor en la publicación*

---

## 6. Aportes de las parejas

### Nelson Escalante (@nescalanterocha-dev) y Camilo Stuardo (@camilo191)
* **Módulo desarrollado:** *[3 / RF3]* y *[4 / RF4]*
* **Rama:** ["Publicación"](https://github.com/nescalanterocha-dev/CalendarioEvaluaciones/tree/Publicacion) y ["MejoraMergeRF123"](https://github.com/nescalanterocha-dev/CalendarioEvaluaciones/tree/MejorasMergeRF123)
* **Resultado obtenido:** : En la rama se permite el registro de una evaluación con curso, fecha, tipo, número y una descripción. Se creó el apartado para crear evaluaciones en "evaluacion/create/" . Se logró que se asigne de forma automática el usuario a la evaluación. Esto observándose desde el panel de administrador.
* **Decisiones técnicas:** : Se conectó a los usuarios con los estudiantes como una relación 1-1 y se eliminó la opción de ingresar la ID del autor al crear.

### Cristóbal Contreras (@cristobalrcbravo18-star) y Moisés Bravo (@Kabrochico)
* **Módulo desarrollado:** *[1 / RF1]* y *[5 / RF5]*
* **Rama:** ["RF5"](https://github.com/nescalanterocha-dev/CalendarioEvaluaciones/tree/RF5)
* **Resultado obtenido:** : Los usuarios pueden ingresar en el LOGIN y salir por el LOGOUT, ademas que un usuario no puede entrar dos veces al mismo tiempo y cada usuario puede editar y borrar las evaluaciones que sube.

### Benjamín Herrera (@Benja-math) y Sergio García (@sergiorexg)
* **Módulo desarrollado:** *[2 / RF2]*
* **Rama:** ["RF2"](https://github.com/nescalanterocha-dev/CalendarioEvaluaciones/tree/RF2) y ["prueba-merge-rama4-RF2"](https://github.com/nescalanterocha-dev/CalendarioEvaluaciones/tree/prueba-merge-rama4-RF2)
* **Resultado obtenido:** : Se logra visualizar el calendario con las evaluaciones que se encuentran en la base de datos. Además, se cuenta con un filtrado por curso, además de recorrer meses pasados y futuros.


