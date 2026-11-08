from sqlalchemy import String, ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import date

from basedatos import Base


class Alumno(Base):
    __tablename__ = "alumnos"

    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(120), unique=True)

    # Relación 1:N: un alumno puede tener muchas tareas,
    # pero cada tarea pertenece a un solo alumno.
    tareas: Mapped[list["Tarea"]] = relationship(back_populates="alumno", order_by="Tarea.id")  

    # Relación N:M: un alumno puede estar inscrito en varios cursos
    # y un curso puede tener varios alumnos. Se utiliza Inscripcion
    # como tabla intermedia. viewonly=True evita gestionar esta
    # relación directamente, ya que Inscripcion tiene sus propios datos.
    cursos: Mapped[list["Curso"]] = relationship(
    secondary="inscripciones",
    back_populates="alumnos",
    viewonly=True,
    order_by="Curso.id"
    )
    inscripciones: Mapped[list["Inscripcion"]] = relationship(
    back_populates="alumno",
    order_by="Inscripcion.id"
    )

    def __repr__(self):
        return f"<Alumno {self.id}: {self.nombre}>" 

    
class Tarea(Base):

    __tablename__ = "tareas"

    id: Mapped[int] = mapped_column(primary_key=True)
    descripcion: Mapped[str] = mapped_column(String(200))
    completada: Mapped[bool] = mapped_column(default=False)
    tipo: Mapped[str] = mapped_column(String(20), default="normal")
    fecha_limite: Mapped[str | None] = mapped_column(String(40), default=None)
    alumno_id: Mapped[int] = mapped_column(ForeignKey("alumnos.id"))

    # Relación N:1: muchas tareas pueden pertenecer al mismo alumno,
    # pero cada tarea tiene un único alumno responsable.
    alumno: Mapped["Alumno"] = relationship(back_populates="tareas") 

    __mapper_args__ = {"polymorphic_on": "tipo", "polymorphic_identity": "normal"}

    def completar(self):
        self.completada = True

    def mostrar(self):
        estado = "completada" if self.completada else "pendiente"
        return f"{self.descripcion} - {estado}"
    


class TareaUrgente(Tarea):
    __mapper_args__ = {"polymorphic_identity": "urgente"}

    def mostrar(self):
        return f"¡URGENTE! {super().mostrar()} (vence el {self.fecha_limite})"


class Curso(Base):
    __tablename__ = "cursos"

    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100), unique=True)
    profesor: Mapped[str] = mapped_column(String(100))

    # Relación N:M: un curso puede tener varios alumnos
    # y cada alumno puede cursar varias materias. La tabla
    # intermedia es Inscripcion, que almacena datos propios.
    # viewonly=True deja la gestión de las altas a Inscripcion.
    alumnos: Mapped[list["Alumno"]] = relationship(
    secondary="inscripciones",
    back_populates="cursos",
    viewonly=True,
    order_by="Alumno.id"
    )
    # Relación 1:N: un curso puede tener muchas inscripciones,
    # pero cada inscripción corresponde a un solo curso.
    inscripciones: Mapped[list["Inscripcion"]] = relationship(
    back_populates="curso",
    order_by="Inscripcion.id"
    )


class Inscripcion(Base):

    __tablename__ = "inscripciones"

    __table_args__ = (
    UniqueConstraint(
        "alumno_id",
        "curso_id",
        name="uq_inscripciones_alumno_curso"
        ),
    )
   
    id: Mapped[int] = mapped_column(primary_key=True)
    alumno_id: Mapped[int] = mapped_column(
    ForeignKey("alumnos.id")
    )

    curso_id: Mapped[int] = mapped_column(
    ForeignKey("cursos.id")
    )
    # Relación N:1: muchas inscripciones pueden corresponder
    # al mismo alumno, pero cada inscripción tiene un solo alumno.
    alumno: Mapped["Alumno"] = relationship(
    back_populates="inscripciones"
    )

    # Relación N:1: muchas inscripciones pueden corresponder
    # al mismo curso, pero cada inscripción pertenece a un solo curso.
    curso: Mapped["Curso"] = relationship(
    back_populates="inscripciones"
    )

    fecha_inscripcion: Mapped[date] = mapped_column(default=date.today)

    def __repr__(self):
        return f"<Inscripcion alumno={self.alumno_id} curso={self.curso_id}>"
