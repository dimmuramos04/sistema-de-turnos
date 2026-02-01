"""Restaurar registrado_por_id con FIX para Render

Revision ID: a9ebf0b059d7
Revises: 62d12d42393f
"""
from alembic import op
import sqlalchemy as sa
# Importamos Exception general para no depender de librerías específicas
import logging

# revision identifiers, used by Alembic.
revision = 'a9ebf0b059d7'
down_revision = '62d12d42393f'
branch_labels = None
depends_on = None

def upgrade():
    # 1. Agregamos la columna
    with op.batch_alter_table('ticket', schema=None) as batch_op:
        batch_op.add_column(sa.Column('registrado_por_id', sa.Integer(), nullable=True))

    # 2. Creamos la relación intentando ponerle nombre
    with op.batch_alter_table('ticket', schema=None) as batch_op:
        # Usamos un try/except aquí también por seguridad en SQLite
        try:
            batch_op.create_foreign_key('fk_ticket_usuario_registrador', 'usuario', ['registrado_por_id'], ['id'])
        except Exception:
            pass # Si falla al crear (raro), seguimos.

def downgrade():
    with op.batch_alter_table('ticket', schema=None) as batch_op:
        
        # --- BLOQUE DE SEGURIDAD MÁXIMA ---
        try:
            # Intentamos borrar la restricción por nombre
            batch_op.drop_constraint('fk_ticket_usuario_registrador', type_='foreignkey')
        except Exception as e:
            # Si falla (porque no existe, tiene otro nombre, etc.), imprimimos y SEGUIMOS.
            # No permitimos que el error detenga el deploy.
            print(f"DEPLOY FIX: No se pudo borrar constraint (probablemente no existe). Ignorando error: {e}")
        # ----------------------------------

        # Borramos la columna
        batch_op.drop_column('registrado_por_id')