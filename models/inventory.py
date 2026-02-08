from sqlalchemy import Column, String, Integer, ForeignKey
from sqlalchemy.orm import relationship
from db.base import Base

class Inventory(Base):
   __tablename__ = "inventories"
   
   id = Column(Integer, primary_key=True, autoincrement=True)
   name = Column(String, nullable=False)
   quantity = Column(Integer, nullable = False)
   price = Column(Integer, nullable = False)
   user_id = Column(Integer, ForeignKey("users.id"), nullable = False)
   user = relationship("User", back_populates = "inventories")
