import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# Cargamos las variables del archivo .env
load_dotenv()

# Obtenemos la URL de conexión
URL_BASE_DE_DATOS = os.getenv("DATABASE_URL")

if not URL_BASE_DE_DATOS:
    raise RuntimeError("Falta configurar DATABASE_URL en el archivo .env")

motor = create_engine(URL_BASE_DE_DATOS)

Sesion = sessionmaker(bind=motor)


class Base(DeclarativeBase):
    pass