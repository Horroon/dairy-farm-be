from sqlalchemy import Integer, String, Column, ForeignKey
from sqlalchemy.orm import relationship
from db.base import Base

class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True, nullable = False, unique = True)
    name = Column(String, nullable = False)
    unit_price = Column(Integer, nullable = False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    user = relationship("User", back_populates="products")