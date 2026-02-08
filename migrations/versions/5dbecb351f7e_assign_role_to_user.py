"""assign role to user

Revision ID: 5dbecb351f7e
Revises: 78b9764abcdf
Create Date: 2026-01-11 14:43:30.637415

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '5dbecb351f7e'
down_revision = '78b9764abcdf'
branch_labels = None
depends_on = None


def upgrade():
	conn = op.get_bind()
	conn.execute(sa.text("""INSERT INTO user_roles(user_id, role_id) SELECT u.id, r.id FROM users u JOIN roles r ON r.code = 'admin' WHERE u.id=1 ON CONFLICT DO NOTHING"""))
	conn.execute(sa.text("""INSERT INTO user_roles(user_id, role_id) SELECT u.id, r.id FROM users u JOIN roles r ON r.code = 'user' WHERE u.id != 1 ON CONFLICT DO NOTHING"""))

def downgrade():
	conn = op.get_bind()
	conn.execute(sa.text("""DELETE FROM user_roles WHERE user_id = 1 AND role_id = (SELECT id FROM roles WHERE code = 'admin')"""))
	conn.execute(sa.text("""DELETE FROM user_roles WHERE user_id != 1 AND role_id = (SELECT id FROM roles WHERE code = 'user')"""))
