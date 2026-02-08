"""create user_roles table

Revision ID: e74e7acef16c
Revises: 42f0a9ad4b39
Create Date: 2026-01-09 11:15:05.427358
"""

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'e74e7acef16c'
down_revision = '42f0a9ad4b39'
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "user_roles",
        sa.Column("user_id", sa.Integer(), sa.ForeignKey("users.id", ondelete="CASCADE"), primary_key=True),
        sa.Column("role_id", sa.Integer(), sa.ForeignKey("roles.id", ondelete="CASCADE"), primary_key=True),
    )


def downgrade():
    op.drop_table("user_roles")