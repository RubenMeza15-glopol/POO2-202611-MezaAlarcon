# ACTIVIDAD 1A - REPOSITORIO SQLALCHEMY: CRUD + CONSULTAS
from estudiante import Estudiante
from repositorio_sqlalchemy import RepositorioSQLAlchemy


def main():
    repo = RepositorioSQLAlchemy()

    estudiantes = [
        Estudiante(1001, "Ana Quispe", 15.5, [14, 18, 14.5]),
        Estudiante(1002, "Juan Mamani", 12.0, [10, 12, 14]),
        Estudiante(1003, "Rosa Flores", 17.0, [16, 18, 17]),
        Estudiante(1004, "Carlos Melendes", 9.5, [8, 10, 10.5]),
        Estudiante(1005, "Hilda Casso", 16.0, [15, 17, 16]),
    ]

    # Guardar (merge permite insertar o actualizar por código).
    for estudiante in estudiantes:
        repo.guardar(estudiante)

    print("ESTUDIANTES REGISTRADOS:")
    for estudiante in repo.listar():
        if 1001 <= estudiante.codigo <= 1005:
            print(estudiante.codigo, estudiante.nombre, estudiante.ppa)

    print("\nESTUDIANTES APROBADOS (PPA >= 10.5):")
    aprobados = [e for e in repo.filtrar_aprobados(10.5) if 1001 <= e.codigo <= 1005]
    for estudiante in aprobados:
        print(estudiante.nombre, estudiante.ppa)

    print("\nRANKING TOP 3:")
    ranking = [e for e in repo.ranking_top_n(3) if 1001 <= e.codigo <= 1005][:3]
    for estudiante in ranking:
        print(estudiante.nombre, estudiante.ppa)

    print("\nBUSCAR ESTUDIANTE 1001:")
    print(repo.buscar(1001))

    print("\nACTIVIDAD 1 FINALIZADA")


if __name__ == "__main__":
    main()
