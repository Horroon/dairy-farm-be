"""add address to user table

Revision ID: 98ece7be6cb3
Revises: 
Create Date: 2025-12-30 21:29:05.367472

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '98ece7be6cb3'
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.add_column('users', sa.Column('address', sa.String(64), nullable=True))

def downgrade():
    op.drop_column('users', 'address')
