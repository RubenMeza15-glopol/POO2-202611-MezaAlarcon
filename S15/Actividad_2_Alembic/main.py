# ACTIVIDAD 2A - DEMOSTRACION ALEMBIC
# Crea una BD inicial SIN email, aplica las dos migraciones y verifica que
# los cinco registros originales se conservan.

from pathlib import Path
from sqlalchemy import create_engine, inspect, text
from alembic import command
from alembic.config import Config
from bootstrap_inicial import crear_bd_inicial


BASE = Path(__file__).resolve().parent
DB = BASE / "academico.db"
DB_URL = f"sqlite:///{DB.as_posix()}"


def main():
    # Para que la demostración siempre empiece desde el esquema anterior a email,
    # se elimina SOLO la BD local de esta carpeta si ya existía.
    if DB.exists():
        DB.unlink()

    print("1. Creando base inicial sin email y con cinco estudiantes...")
    crear_bd_inicial(DB_URL)

    engine = create_engine(DB_URL)
    with engine.connect() as con:
        antes = con.execute(text(
            "SELECT codigo, nombre, ppa, notas FROM estudiante ORDER BY codigo"
        )).all()
    columnas_antes = [c["name"] for c in inspect(engine).get_columns("estudiante")]
    engine.dispose()
    print("   Columnas antes:", columnas_antes)
    print("   Registros antes:", len(antes))

    print("\n2. Aplicando migraciones Alembic hasta head...")
    cfg = Config(str(BASE / "alembic.ini"))
    cfg.set_main_option("script_location", str(BASE / "migrations"))
    cfg.set_main_option("sqlalchemy.url", DB_URL)
    command.upgrade(cfg, "head")

    engine = create_engine(DB_URL)
    inspector = inspect(engine)
    columnas_despues = [c["name"] for c in inspector.get_columns("estudiante")]
    indices = [i["name"] for i in inspector.get_indexes("estudiante")]
    with engine.connect() as con:
        despues = con.execute(text(
            "SELECT codigo, nombre, ppa, notas FROM estudiante ORDER BY codigo"
        )).all()
        revision = con.scalar(text("SELECT version_num FROM alembic_version"))
    engine.dispose()

    sin_perdida = antes == despues
    email_agregado = "email" not in columnas_antes and "email" in columnas_despues
    indice_agregado = "ix_estudiante_nombre" in indices

    print("\n3. Verificación final")
    print("   Columnas después:", columnas_despues)
    print("   Índices:", indices)
    print("   Registros después:", len(despues))
    print("   Datos conservados:", "SÍ" if sin_perdida else "NO")
    print("   Email agregado:", "SÍ" if email_agregado else "NO")
    print("   Índice agregado:", "SÍ" if indice_agregado else "NO")
    print("   Revisión aplicada:", revision)

    if not (sin_perdida and email_agregado and indice_agregado):
        raise SystemExit("La verificación no pasó; revisa la salida anterior.")
    print("\nACTIVIDAD 2 FINALIZADA CORRECTAMENTE")


if __name__ == "__main__":
    main()
