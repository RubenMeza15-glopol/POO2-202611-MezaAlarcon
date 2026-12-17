
# SEMANA 15 - REPOSITORIO EN MEMORIA
# CRUD + CONSULTAS

from estudiante import Estudiante


class RepositorioMemoria:

    def __init__(self):
        self.estudiantes = {}

    # Guardar o actualizar estudiante.
    def guardar(self, estudiante: Estudiante):
        self.estudiantes[estudiante.codigo] = estudiante

    # Buscar estudiante por código.
    def buscar(self, codigo: int):
        return self.estudiantes.get(codigo)

    # Listar todos los estudiantes.
    def listar(self):
        return sorted(
            self.estudiantes.values(),
            key=lambda estudiante: estudiante.codigo
        )

    # Eliminar estudiante.
    def eliminar(self, codigo: int):
        return self.estudiantes.pop(codigo, None) is not None

    # Filtrar estudiantes aprobados.
    def filtrar_aprobados(self, umbral: float = 10.5):
        return sorted(
            [
                estudiante
                for estudiante in self.estudiantes.values()
                if estudiante.ppa >= umbral
            ],
            key=lambda estudiante: estudiante.ppa,
            reverse=True
        )

    # Obtener ranking de los mejores estudiantes.
    def ranking_top_n(self, n: int = 5):
        return sorted(
            self.estudiantes.values(),
            key=lambda estudiante: estudiante.ppa,
            reverse=True
        )[:n]
