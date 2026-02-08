from typing import Optional
from pydantic import BaseModel

class ResponseUser(BaseModel):
    id:int
    name:str
    email:str
    address:Optional[str]
    
    class Config:
     from_attributes = True
   
    
class CreateUser(BaseModel):
	name: str
	email: str
	password: str