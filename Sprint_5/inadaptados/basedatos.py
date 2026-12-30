
import os

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

URL_BASE_DE_DATOS = os.environ["DATABASE_URL"]

motor = create_engine(URL_BASE_DE_DATOS)
Sesion = sessionmaker(bind=motor)


class Base(DeclarativeBase):
    pass


def obtener_sesion():
    """Abre una sesión por petición y la cierra al terminar."""
    sesion = Sesion()

    try:
        yield sesion
    finally:
        sesion.close()
