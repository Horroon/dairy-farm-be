from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordBearer
from services import UserService
from sqlalchemy.orm import Session
from utils import get_db, authenticate_user

router = APIRouter(prefix="/users", tags=["users"], dependencies=[authenticate_user()])

@router.get("/{user_id}")
def get_user(user_id: str, db: Session = Depends(get_db)):
    try:
     user_id = int(user_id)
    except ValueError:
        return {"error": "user_id must be an integer"}
    
    return UserService.get_user(user_id, db)

@router.get("/{user_id}/inventories")
def get_inventories(user_id:str, db:Session = Depends(get_db)):
		try:
			return UserService.get_user_inventories(user_id=user_id, db=db)
		except ValueError:
			return {"error": "Having issue while get inventories"}