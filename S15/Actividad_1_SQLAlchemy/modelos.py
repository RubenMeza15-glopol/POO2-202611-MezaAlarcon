# ACTIVIDAD 1A - MODELO ORM SQLALCHEMY
# Este modelo corresponde a la primera actividad: todavía no incluye email.

from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import String, Float, JSON


class Base(DeclarativeBase):
    pass


class EstudianteORM(Base):
    __tablename__ = "estudiante"

    codigo: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(120), nullable=False)
    ppa: Mapped[float] = mapped_column(Float, default=0.0)
    notas: Mapped[list] = mapped_column(JSON, default=list)

    def __repr__(self) -> str:
        return f"EstudianteORM(codigo={self.codigo}, nombre={self.nombre!r})"
