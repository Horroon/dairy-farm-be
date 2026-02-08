"""create role_permission table

Revision ID: 42f0a9ad4b39
Revises: 76bbfaf0c141
Create Date: 2026-01-09 10:32:36.502885

"""
from alembic import op
import sqlalchemy as sa

from sqlalchemy import Integer, String


# revision identifiers, used by Alembic.
revision = '42f0a9ad4b39'
down_revision = '76bbfaf0c141'
branch_labels = None
depends_on = None


def upgrade():
    op.create_table("role_permissions",
	sa.Column("role_id", sa.Integer, sa.ForeignKey("roles.id", ondelete="CASCADE"), primary_key=True),
	sa.Column("permission_id", sa.Integer, sa.ForeignKey("permissions.id", ondelete="CASCADE"), primary_key=True))
        
def downgrade():
    op.execute("DROP TABLE IF EXISTS role_permissions")