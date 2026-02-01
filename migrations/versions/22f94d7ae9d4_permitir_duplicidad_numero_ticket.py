"""Permitir duplicidad numero ticket

Revision ID: 22f94d7ae9d4
Revises: a9ebf0b059d7
Create Date: 2026-02-01 18:57:44.490211

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.engine import reflection # <--- IMPORTANTE

# revision identifiers, used by Alembic.
revision = '22f94d7ae9d4'
down_revision = 'a9ebf0b059d7'
branch_labels = None
depends_on = None


def upgrade():
    # 1. Obtenemos una conexión activa para inspeccionar la BD
    bind = op.get_bind()
    inspector = reflection.Inspector.from_engine(bind)

    # 2. Obtenemos la lista real de restricciones UNIQUE que tiene la tabla 'ticket'
    # Esto funcionará distinto en SQLite (lista vacía o nombres raros) y Render (lista con el nombre correcto)
    constraints = inspector.get_unique_constraints('ticket')
    
    # Extraemos solo los nombres para verificar fácil
    constraint_names = [c['name'] for c in constraints]

    with op.batch_alter_table('ticket', schema=None) as batch_op:
        # 3. CONDICIONAL: Solo borramos si el nombre existe en la lista
        if 'ticket_numero_ticket_key' in constraint_names:
            batch_op.drop_constraint('ticket_numero_ticket_key', type_='unique')
        
        # 4. Además, forzamos que la columna no sea única (Para reconstruir la tabla en SQLite)
        batch_op.alter_column('numero_ticket', unique=False)


def downgrade():
    with op.batch_alter_table('ticket', schema=None) as batch_op:
        # Si volvemos atrás, intentamos recrear la restricción
        # Nota: Esto podría fallar en SQLite si ya existe, pero para downgrade es aceptable por ahora.
        batch_op.create_unique_constraint('ticket_numero_ticket_key', ['numero_ticket'])