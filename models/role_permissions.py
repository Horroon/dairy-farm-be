from sqlalchemy import Integer, String, Column, ForeignKey
from db.base import Base

class RolePermission(Base):
    __tablename__ = "role_permissions"
    Base.metadata
    role_id = Column(Integer,ForeignKey("roles.id"),primary_key = True)
    permission_id = Column(Integer, ForeignKey("permissions.id"), primary_key = True)