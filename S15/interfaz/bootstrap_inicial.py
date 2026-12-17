
# SEMANA 15 - BASE DE DATOS INICIAL
# PREPARACIÓN PARA MIGRACIONES ALEMBIC

import json

from sqlalchemy import create_engine, text


def crear_bd_inicial(db_url: str):
    """
    Crea una base de datos inicial sin la columna email.
    Se utiliza para probar las migraciones de Alembic.
    """

    engine = create_engine(db_url)

    try:
        with engine.begin() as conexion:

            # Crear la tabla inicial sin email.
            conexion.execute(text("""
                CREATE TABLE estudiante (
                    codigo INTEGER PRIMARY KEY,
                    nombre VARCHAR(120) NOT NULL,
                    ppa FLOAT NOT NULL,
                    notas JSON NOT NULL
                )
            """))

            # Insertar cinco estudiantes de prueba.
            estudiantes = [
                (1001, "Ana Quispe", 15.5, [14, 18, 14.5]),
                (1002, "Juan Mamani", 12.0, [10, 12, 14]),
                (1003, "Rosa Flores", 17.0, [16, 18, 17]),
                (1004, "Carlos Melendes", 9.5, [8, 10, 10.5]),
                (1005, "Hilda Casso", 16.0, [15, 17, 16])
            ]

            for codigo, nombre, ppa, notas in estudiantes:
                conexion.execute(
                    text("""
                        INSERT INTO estudiante
                        (codigo, nombre, ppa, notas)
                        VALUES (:codigo, :nombre, :ppa, :notas)
                    """),
                    {
                        "codigo": codigo,
                        "nombre": nombre,
                        "ppa": ppa,
                        "notas": json.dumps(notas)
                    }
                )

    finally:
        engine.dispose()
