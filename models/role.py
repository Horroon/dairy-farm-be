from sqlalchemy import Column, String, Integer
from sqlalchemy.orm import relationship
from db.base import Base
from .user_roles import user_roles

class Role(Base):
   __tablename__ = "roles"
   
   id = Column(Integer, primary_key=True, autoincrement=True)
   name = Column(String, nullable=False)
   code = Column(String, unique=True, nullable=False)
   permissions = relationship('Permission', secondary='role_permissions', back_populates="roles")
   users = relationship("User", secondary=user_roles, back_populates="roles")