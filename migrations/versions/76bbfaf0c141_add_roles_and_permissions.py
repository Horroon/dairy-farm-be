"""add roles and permissions

Revision ID: 76bbfaf0c141
Revises: 226affe940b5
Create Date: 2026-01-07 18:55:16.571002

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.sql import table, column
from sqlalchemy import String, Integer


# revision identifiers, used by Alembic.
revision = '76bbfaf0c141'
down_revision = '226affe940b5'
branch_labels = None
depends_on = None


def upgrade():
	op.create_table(
        'roles',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('name', sa.String, nullable=False),
        sa.Column('code', sa.String, unique=True, nullable=False)
    )

	op.create_table(
        'permissions',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('name', sa.String, nullable=False),
        sa.Column('code', sa.String, unique=True, nullable=False)
    )
	roles_table = table("roles", column("id", Integer), column("name", String), column("code", String))
	permissions_table = table("permissions", column("id", Integer), column("name", String), column("code", String))

	op.bulk_insert(roles_table, [{"name":"Admin", "code":"admin"},{"name": "User", "code": "user"}])
	op.bulk_insert(permissions_table, [{"name":"Read", "code":"read"}, {"name": "Write", "code": "write"}, {"name": "Delete", "code": "delete"}])
    # ### end Alembic commands ###


def downgrade():
    op.execute("DROP TABLE IF EXISTS permissions")
    op.execute("DROP TABLE IF EXISTS roles")
