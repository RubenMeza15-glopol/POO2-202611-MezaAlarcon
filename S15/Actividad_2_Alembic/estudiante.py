
# SEMANA 15 - ACTIVIDAD 1
# MODELO ESTUDIANTE

from dataclasses import dataclass, field


@dataclass
class Estudiante:
    # Código único del estudiante.
    codigo: int

    # Nombre completo.
    nombre: str

    # Promedio ponderado acumulado.
    ppa: float = 0.0

    # Lista de notas del estudiante.
    notas: list[float] = field(default_factory=list)

    # Correo electrónico del estudiante.
    email: str | None = None
