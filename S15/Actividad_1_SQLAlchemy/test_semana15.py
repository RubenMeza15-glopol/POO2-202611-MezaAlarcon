
# SEMANA 15 - PRUEBAS AUTOMATIZADAS
# SQLAlchemy, CRUD, CONSULTAS Y LSP

import pytest

from estudiante import Estudiante
from repositorio_memoria import RepositorioMemoria
from repositorio_sqlalchemy import RepositorioSQLAlchemy
from servicio_estudiante import ServicioEstudiante


@pytest.fixture
def estudiantes():
    return [
        Estudiante(1, "Ana Quispe", 15.5, [14, 17, 15]),
        Estudiante(2, "Juan Mamani", 12.0, [10, 12, 14]),
        Estudiante(3, "Rosa Flores", 17.0, [16, 18, 17]),
    ]


@pytest.fixture(params=["memoria", "sqlite"])
def servicio(request, tmp_path):
    if request.param == "memoria":
        repo = RepositorioMemoria()
    else:
        url = f"sqlite:///{tmp_path / 'prueba.db'}"
        repo = RepositorioSQLAlchemy(url=url)

    return ServicioEstudiante(repo)


def test_registrar_y_listar(servicio, estudiantes):
    for estudiante in estudiantes:
        servicio.registrar(estudiante)

    assert len(servicio.listar()) == 3


def test_buscar_estudiante(servicio, estudiantes):
    servicio.registrar(estudiantes[0])

    encontrado = servicio.buscar(1)

    assert encontrado is not None
    assert encontrado.nombre == "Ana Quispe"


def test_no_permitir_codigo_duplicado(servicio, estudiantes):
    servicio.registrar(estudiantes[0])

    with pytest.raises(ValueError):
        servicio.registrar(estudiantes[0])


def test_eliminar_estudiante(servicio, estudiantes):
    servicio.registrar(estudiantes[0])

    assert servicio.eliminar(1) is True
    assert servicio.buscar(1) is None


def test_filtrar_aprobados(servicio, estudiantes):
    for estudiante in estudiantes:
        servicio.registrar(estudiante)

    aprobados = servicio.filtrar_aprobados(10.5)

    assert len(aprobados) == 3
    assert all(e.ppa >= 10.5 for e in aprobados)


def test_ranking_top_n(servicio, estudiantes):
    for estudiante in estudiantes:
        servicio.registrar(estudiante)

    ranking = servicio.ranking_top_n(2)

    assert len(ranking) == 2
    assert ranking[0].nombre == "Rosa Flores"
    assert ranking[1].nombre == "Ana Quispe"


def test_actualizar_estudiante(servicio, estudiantes):
    servicio.registrar(estudiantes[0])

    actualizado = Estudiante(
        1, "Ana Quispe", 18.0, [18, 18, 18]
    )

    servicio.actualizar(actualizado)

    assert servicio.buscar(1).ppa == 18.0
