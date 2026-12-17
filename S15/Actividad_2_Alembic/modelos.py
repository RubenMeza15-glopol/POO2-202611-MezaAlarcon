
# SEMANA 15 - MODELOS SQLALCHEMY
# ACTIVIDAD 2A - ALEMBIC

from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import String, Float, JSON


# Clase base para los modelos
class Base(DeclarativeBase):
    pass


# Modelo de estudiante
class EstudianteORM(Base):

    __tablename__ = "estudiante"

    # Código del estudiante (clave primaria)
    codigo: Mapped[int] = mapped_column(
        primary_key=True
    )

    # Nombre del estudiante
    nombre: Mapped[str] = mapped_column(
        String(120),
        nullable=False
    )

    # Nuevo campo email (migración Alembic)
    email: Mapped[str | None] = mapped_column(
        String(150),
        nullable=True
    )

    # Promedio ponderado acumulado
    ppa: Mapped[float] = mapped_column(
        Float,
        default=0.0
    )

    # Lista de notas
    notas: Mapped[list] = mapped_column(
        JSON,
        default=list
    )

    def __repr__(self) -> str:
        return (
            f"EstudianteORM("
            f"codigo={self.codigo}, "
            f"nombre={self.nombre}, "
            f"email={self.email})"
        )
