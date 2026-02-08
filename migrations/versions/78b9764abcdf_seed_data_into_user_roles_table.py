"""seed data into user_roles table

Revision ID: 78b9764abcdf
Revises: e74e7acef16c
Create Date: 2026-01-09 11:41:34.666245

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '78b9764abcdf'
down_revision = 'e74e7acef16c'
branch_labels = None
depends_on = None


def upgrade():
	conn = op.get_bind()
	conn.execute(sa.text("""INSERT INTO role_permissions (role_id, permission_id) SELECT r.id, p.id FROM roles r JOIN permissions p ON p.code IN ('read','write','delete') WHERE r.code='admin' ON CONFLICT DO NOTHING """))
	conn.execute(sa.text("""INSERT INTO role_permissions (role_id, permission_id) SELECT r.id, p.id FROM roles r JOIN permissions p ON p.code ='read' WHERE r.code='user' ON CONFLICT DO NOTHING """))

def downgrade():
	conn = op.get_bind()
	conn.execute(sa.text("""DELETE FROM role_permissions"""))