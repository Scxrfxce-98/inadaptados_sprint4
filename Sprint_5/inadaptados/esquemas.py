from pydantic import BaseModel, ConfigDict


# Clase para crear una tarea.
# Recibe la descripción, el estado, el tipo, la fecha límite y el alumno.
class TareaCrear(BaseModel):
    descripcion: str
    completada: bool = False
    tipo: str = "normal"
    fecha_limite: str | None = None
    alumno_id: int


# Clase para actualizar una tarea.
# Permite actualizar los datos de una tarea existente.
class TareaActualizar(BaseModel):
    descripcion: str
    completada: bool
    tipo: str = "normal"
    fecha_limite: str | None = None
    alumno_id: int


# Clase para devolver los datos de una tarea desde la API.
class TareaLeer(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    descripcion: str
    completada: bool
    tipo: str
    fecha_limite: str | None
    alumno_id: int