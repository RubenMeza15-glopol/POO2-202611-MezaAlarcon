
"""crear_indice_nombre

Revision ID: f27c91a6d302
Revises: e839ace4816d
"""

from typing import Sequence, Union

from alembic import op


# Identificadores de migración.
revision: str = 'f27c91a6d302'
down_revision: Union[str, Sequence[str], None] = 'e839ace4816d'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Crear índice para el nombre del estudiante."""
    op.create_index(
        'ix_estudiante_nombre',
        'estudiante',
        ['nombre'],
        unique=False
    )


def downgrade() -> None:
    """Eliminar índice."""
    op.drop_index(
        'ix_estudiante_nombre',
        table_name='estudiante'
    )
