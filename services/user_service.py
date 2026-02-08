from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer
from typing import Optional
from sqlalchemy.orm import Session
from schemas import CreateUser, ResponseUser, InventoryInput, ProductInput, InventoryOutput, ProductOutput
from models import User
from services import AuthService
from utils import get_db

auth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

class UserService:
	def create_user(self, user: CreateUser, db: Session) -> ResponseUser:
		# import here to avoid changing top-level imports

		user_data = user.dict(exclude_unset=True)
		if "password" in user_data and user_data["password"]:
			auth_service = AuthService()
			user_data["password"] = auth_service.hash_password(user_data["password"])

		db_user = User(**user_data)
		db.add(db_user)
		db.commit()
		db.refresh(db_user)
		return ResponseUser.from_orm(db_user)

	@staticmethod
	def get_user(user_id: int, db: Session) -> Optional[ResponseUser]:
		print('user_id ', user_id)
		db_user = db.query(User).filter(User.id == user_id).first()
		return ResponseUser.from_orm(db_user) if db_user else None
    
	@staticmethod
	def get_current_user(token:str = Depends(auth2_scheme), db:Session = Depends(get_db)):
		auth_service = AuthService()
		payload = auth_service.verify_token(token=token)
		if payload:
			user_id = payload.get('sub')
			db_user = db.query(User).filter(User.id == user_id).first()
			return ResponseUser.from_orm(db_user) 
		return False
   
	@staticmethod
	def get_user_inventories(user_id:int, db:Session = Depends(get_db)):
         inventories = db.query(User).filter(User.id == user_id).first().inventories
         print(inventories)
         return inventories
      
	@staticmethod
	def create_user_inventory(token:str = Depends(auth2_scheme), ):
		user_id = AuthService().verify_token(token=token).get('sub')
        
		return ""