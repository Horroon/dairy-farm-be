from typing import Optional
from pydantic import BaseModel

class InventoryInput(BaseModel):
		name:str
		quantity: str
      
class InventoryOutput(BaseModel):
		id:int
		name:str
		quantity:int
		price:int

		class Config:
			from_attributes = True