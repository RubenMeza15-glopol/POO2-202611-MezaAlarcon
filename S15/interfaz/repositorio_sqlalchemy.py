
# SEMANA 15 - REPOSITORIO SQLALCHEMY
# CRUD + CONSULTAS

from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session
from typing import Optional

from modelos import Base, EstudianteORM
from estudiante import Estudiante


# Repositorio encargado de administrar los estudiantes.
class RepositorioSQLAlchemy:

    # Constructor: permite recibir una URL de conexión.
    def __init__(self, url: str = "sqlite:///academico.db") -> None:
        self.engine = create_engine(url, echo=False)

        # Creamos las tablas si todavía no existen.
        Base.metadata.create_all(self.engine)

    # 1. GUARDAR O ACTUALIZAR ESTUDIANTE
    def guardar(self, estudiante: Estudiante) -> None:

        with Session(self.engine) as s:
            orm = s.get(EstudianteORM, estudiante.codigo)

            if orm is None:
                # Si no existe, se registra un nuevo estudiante.
                orm = EstudianteORM(
                    codigo=estudiante.codigo,
                    nombre=estudiante.nombre,
                    email=estudiante.email,
                    ppa=estudiante.ppa,
                    notas=estudiante.notas
                )
                s.add(orm)

            else:
                # Si existe, se actualizan sus datos.
                orm.nombre = estudiante.nombre
                orm.email = estudiante.email
                orm.ppa = estudiante.ppa
                orm.notas = estudiante.notas

            s.commit()

    # 2. BUSCAR ESTUDIANTE POR CÓDIGO
    def buscar(self, cod: int) -> Optional[Estudiante]:

        with Session(self.engine) as s:
            orm = s.get(EstudianteORM, cod)
            return self._dom(orm)

    # 3. LISTAR TODOS LOS ESTUDIANTES
    def listar(self) -> list[Estudiante]:

        with Session(self.engine) as s:
            stmt = (
                select(EstudianteORM)
                .order_by(EstudianteORM.codigo)
            )

            return [
                self._dom(orm)
                for orm in s.scalars(stmt).all()
            ]

    # 4. ELIMINAR ESTUDIANTE POR CÓDIGO
    def eliminar(self, cod: int) -> bool:

        with Session(self.engine) as s:
            orm = s.get(EstudianteORM, cod)

            if orm is None:
                return False

            s.delete(orm)
            s.commit()
            return True

    # 5. FILTRAR ESTUDIANTES APROBADOS
    def filtrar_aprobados(
        self,
        umbral: float = 10.5
    ) -> list[Estudiante]:

        with Session(self.engine) as s:
            stmt = (
                select(EstudianteORM)
                .where(EstudianteORM.ppa >= umbral)
                .order_by(EstudianteORM.ppa.desc())
            )

            return [
                self._dom(orm)
                for orm in s.scalars(stmt).all()
            ]

    # 6. OBTENER RANKING DE LOS MEJORES
    def ranking_top_n(
        self,
        n: int = 5
    ) -> list[Estudiante]:

        with Session(self.engine) as s:
            stmt = (
                select(EstudianteORM)
                .order_by(EstudianteORM.ppa.desc())
                .limit(n)
            )

            return [
                self._dom(orm)
                for orm in s.scalars(stmt).all()
            ]

    # 7. CONVERTIR MODELO ORM A ESTUDIANTE
    @staticmethod
    def _dom(
        orm: Optional[EstudianteORM]
    ) -> Optional[Estudiante]:

        if orm is None:
            return None

        return Estudiante(
            codigo=orm.codigo,
            nombre=orm.nombre,
            ppa=orm.ppa,
            notas=orm.notas or [],
            email=orm.email
        )
