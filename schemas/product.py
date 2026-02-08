from typing import Optional
from pydantic import BaseModel

class ProductInput(BaseModel):
		name:str
		unit_price: str
      
class ProductOutput(BaseModel):
		id:int
		name:str
		unit_price:int

		class Config:
			from_attributes = True