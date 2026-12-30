# Sistema de Gestión de Inadaptados v7

## Descripción

Proyecto desarrollado durante el Sprint 5 del curso de Backend con Python de Inadaptados.

Consiste en una API REST construida con **FastAPI**, conectada a una base de datos **PostgreSQL** mediante **SQLAlchemy**. Su objetivo es permitir la gestión de tareas asociadas a los alumnos del sistema.

La aplicación corre localmente mediante Uvicorn y permite realizar las operaciones CRUD sobre el recurso de tareas.

## Tecnologías utilizadas

- Python
- FastAPI
- Uvicorn
- SQLAlchemy
- PostgreSQL
- Psycopg
- Alembic
- Pydantic

## Archivos principales

- `api.py`: aplicación FastAPI y endpoints para gestionar tareas.
- `esquemas.py`: modelos de Pydantic para validar los datos de entrada y salida.
- `basedatos.py`: conexión a PostgreSQL y administración de sesiones.
- `modelos.py`: modelos de SQLAlchemy del sistema.
- `alembic/`: historial de migraciones de la base de datos.
- `main.py` y `gestor.py`: componentes del sistema de gestión por consola, conservados de los sprints anteriores.

## Instalación y ejecución

Primero se crea y activa un entorno virtual:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

Después se instalan las dependencias:

```powershell
pip install fastapi uvicorn sqlalchemy "psycopg[binary]" alembic
```

Es necesario contar con PostgreSQL instalado y tener creada la base de datos correspondiente al proyecto.

Antes de iniciar la API, se debe configurar la variable de entorno DATABASE_URL con la cadena de conexión a PostgreSQL. En PowerShell se puede establecer para la sesión actual mediante $env:DATABASE_URL = "postgresql+psycopg://USUARIO:CONTRASEÑA@localhost:5432/BASE_DE_DATOS". No se deben publicar credenciales reales en el repositorio.

Para iniciar la API:

```powershell
uvicorn api:app --reload
```

La aplicación estará disponible en:

`http://127.0.0.1:8000`

La documentación automática de FastAPI se encuentra en:

`http://127.0.0.1:8000/docs`

## Endpoints disponibles

| Método | Endpoint | Descripción |
|---|---|---|
| GET | `/tareas` | Consultar todas las tareas. |
| GET | `/tareas/{tarea_id}` | Consultar una tarea por su ID. |
| POST | `/tareas` | Crear una tarea. |
| PUT | `/tareas/{tarea_id}` | Actualizar una tarea. |
| DELETE | `/tareas/{tarea_id}` | Eliminar una tarea. |

Los endpoints utilizan sesiones de SQLAlchemy para consultar y modificar los registros almacenados en PostgreSQL.

## Persistencia de datos

Se comprobó la persistencia mediante la creación de una tarea desde la documentación `/docs`.

Posteriormente se verificó que el registro existiera en PostgreSQL, se apagó el servidor con `Ctrl+C` y se inició nuevamente.

Al consultar `/tareas`, el registro continuó disponible, confirmando que los datos permanecen almacenados en la base de datos y no dependen de una lista en memoria.

## Límite conocido

Actualmente, cuando se consulta `GET /tareas/{id}` utilizando un identificador que no existe, la API devuelve un error 500 (`Internal Server Error`) en lugar de un aviso claro.

Esto ocurre porque la consulta no encuentra ningún registro y el molde de salida no puede construir la respuesta.

**Pendiente de resolver:** implementar un manejo adecuado para los recursos que no existen.

## Alcance del Sprint 5

En esta versión se expone el recurso de tareas mediante una API REST con las cinco operaciones CRUD, validación de datos mediante Pydantic y persistencia en PostgreSQL.

La API todavía no cuenta con autenticación, ya que esta funcionalidad no forma parte de los requisitos de este sprint.