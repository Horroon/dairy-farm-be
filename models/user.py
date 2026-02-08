from sqlalchemy import Column, String, Integer
from sqlalchemy.orm import relationship
from db.base import Base
from .user_roles import user_roles

class User(Base):
   __tablename__ = "users"
   
   id = Column(Integer, primary_key=True, autoincrement=True)
   name = Column(String, nullable=False)
   email = Column("email", String, unique=True, nullable=False)
   password = Column(String, nullable=True)
   address = Column(String, nullable=True)
   picture = Column(String, nullable=True)
   inventories = relationship("Inventory",back_populates="user",cascade="all, delete-orphan")
   products = relationship('Product', back_populates = "user", cascade="all, delete-orphan")
   roles = relationship("Role", secondary=user_roles, back_populates="users")
   refresh_tokens = relationship("RefreshToken", back_populates="user", cascade="all, delete-orphan")