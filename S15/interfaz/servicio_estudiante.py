
# SEMANA 15 - SERVICIO DE ESTUDIANTES
# COMPATIBLE CON LA INTERFAZ TKINTER

from estudiante import Estudiante


class ServicioEstudiante:

    def __init__(self, repo):
        self.repo = repo

    # Registrar un estudiante.
    def registrar(self, estudiante: Estudiante):
        if self.repo.buscar(estudiante.codigo):
            raise ValueError("El código ya está registrado.")

        self.repo.guardar(estudiante)

    # Buscar un estudiante por código.
    def buscar(self, codigo: int):
        return self.repo.buscar(codigo)

    # Listar todos los estudiantes.
    def listar(self):
        return self.repo.listar()

    # Actualizar un estudiante.
    def actualizar(self, estudiante: Estudiante):
        if not self.repo.buscar(estudiante.codigo):
            raise ValueError("El estudiante no existe.")

        self.repo.guardar(estudiante)

    # Eliminar un estudiante.
    def eliminar(self, codigo: int):
        return self.repo.eliminar(codigo)

    # Filtrar estudiantes aprobados.
    def filtrar_aprobados(self, umbral: float = 10.5):
        return self.repo.filtrar_aprobados(umbral)

    # Obtener los mejores estudiantes.
    def ranking_top_n(self, n: int = 5):
        return self.repo.ranking_top_n(n)
