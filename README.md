# Sistema de Gestión

Proyecto desarrollado con Python, SQLAlchemy, PostgreSQL y Alembic para gestionar tareas, alumnos, cursos e inscripciones.

## Autor

**Desarrollado por:** Javier Macías

**Proyecto:** Sprint 4 - Backend con Python

## Tecnologías utilizadas

- Python
- PostgreSQL
- SQLAlchemy
- Alembic

## Instalación y configuración

1. Instalar las dependencias:

   ```bash
   pip install -r requirements.txt
   ```

2. Configurar las credenciales de conexión a PostgreSQL en el archivo `.env`, tomando como referencia `.env.example`.

3. Aplicar todas las migraciones:

   ```bash
   alembic upgrade head
   ```

4. Ejecutar el programa:

   ```bash
   python main.py
   ```

## Migraciones de base de datos

El proyecto utiliza Alembic para administrar los cambios en el esquema de PostgreSQL.

Las migraciones se ejecutan en el siguiente orden:

| Revisión | Descripción |
|---|---|
| `2cfa20727275` | Creación del esquema inicial del sistema de gestión. |
| `8c645d566daa` | Agrega la fecha de inscripción a las inscripciones. |
| `f25ff4d2a29a` | Agrega una restricción de unicidad a las inscripciones. |

### Comandos de Alembic

Consultar el historial:

```bash
alembic history
```

Consultar la revisión actual:

```bash
alembic current
```

Aplicar todas las migraciones:

```bash
alembic upgrade head
```

Revertir la última migración:

```bash
alembic downgrade -1
```

Revertir todas las migraciones:

```bash
alembic downgrade base
```

## Verificación

Para comprobar el funcionamiento del proyecto:

1. Verificar que PostgreSQL esté disponible.
2. Aplicar las migraciones con `alembic upgrade head`.
3. Confirmar la revisión actual con `alembic current`.
4. Ejecutar `python main.py` y comprobar las operaciones de tareas, alumnos, cursos e inscripciones.

