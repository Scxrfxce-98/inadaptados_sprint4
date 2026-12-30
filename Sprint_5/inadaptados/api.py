# Límite conocido:
# GET /tareas/{id} con un id que no existe devuelve 500 en vez de
# un aviso claro. La consulta no encuentra nada y el molde de salida
# no puede armar la respuesta. Pendiente de resolver.

from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from esquemas import TareaActualizar, TareaCrear, TareaLeer
from modelos import Tarea
from basedatos import obtener_sesion


app = FastAPI(
    title="Sistema de Gestión de Inadaptados",
    version="7.0"
)


@app.get("/")
def raiz():
    return {"mensaje": "Sistema de Gestión de Inadaptados, en línea"}


# GET: listar todas las tareas
@app.get("/tareas", response_model=list[TareaLeer])
def listar_tareas(sesion: Session = Depends(obtener_sesion)):
    return sesion.query(Tarea).order_by(Tarea.id).all()


# GET: consultar una tarea por su número
@app.get("/tareas/{tarea_id}", response_model=TareaLeer)
def ver_tarea(tarea_id: int, sesion: Session = Depends(obtener_sesion)):
    return sesion.get(Tarea, tarea_id)


# POST: crear una tarea
@app.post("/tareas", response_model=TareaLeer, status_code=201)
def crear_tarea(datos: TareaCrear, sesion: Session = Depends(obtener_sesion)):
    tarea = Tarea(**datos.model_dump())

    sesion.add(tarea)
    sesion.commit()
    sesion.refresh(tarea)

    return tarea


# PUT: actualizar una tarea
@app.put("/tareas/{tarea_id}", response_model=TareaLeer)
def actualizar_tarea(
    tarea_id: int,
    datos: TareaActualizar,
    sesion: Session = Depends(obtener_sesion)
):
    tarea = sesion.get(Tarea, tarea_id)

    for campo, valor in datos.model_dump().items():
        setattr(tarea, campo, valor)

    sesion.commit()
    sesion.refresh(tarea)

    return tarea


# DELETE: eliminar una tarea
@app.delete("/tareas/{tarea_id}", status_code=204)
def borrar_tarea(tarea_id: int, sesion: Session = Depends(obtener_sesion)):
    tarea = sesion.get(Tarea, tarea_id)

    sesion.delete(tarea)
    sesion.commit()

    return None


# ===== esquemas.py =====
# TODO: los tres moldes. Cada uno lleva arriba un comentario que dice para qué sirve.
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


# ===== basedatos.py =====
# TODO: motor, fábrica de sesiones, Base y obtener_sesion. La cadena de conexión
#       vive aquí y en ningún otro lado.
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

URL_BASE_DE_DATOS = "postgresql+psycopg://postgres:Raven2025@localhost:5432/biblioteca_api"

motor = create_engine(URL_BASE_DE_DATOS)
Sesion = sessionmaker(bind=motor)


class Base(DeclarativeBase):
    pass 

def obtener_sesion(): # Cada que se haga una petición a un endpoint obtendremos una sesión y la cerrara
    """Dependencia de FastAPI: abre una sesión por petición y la cierra al terminar."""
    sesion = Sesion()

    try:
        yield sesion
    finally:
        sesion.close()