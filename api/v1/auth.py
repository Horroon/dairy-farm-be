from fastapi import APIRouter, Depends, Cookie
from fastapi.security import OAuth2PasswordRequestForm
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from typing import Optional
from utils import get_db
import os
from services import AuthService,UserService
from schemas import CreateUser, GoogleLoginInput 

auth_router = APIRouter(prefix='/auth', tags=["auth"])

REFRESH_TOKEN_EXPIRY = int(os.getenv("JWT_REFRESH_TOKEN_EXPIRE_TIME", 300))
ACCESS_TOKEN_EXPIRY = int(os.getenv("JWT_ACCESS_TOKEN_EXPIRE_TIME", 30))

@auth_router.post('/login')
def login(login_form:OAuth2PasswordRequestForm = Depends(), db:Session = Depends(get_db)):
    user_name = login_form.username
    password = login_form.password
    auth_service = AuthService()
    return auth_service.login(email=user_name, password=password, db=db)

@auth_router.post('/google-login')
def google_login(data: GoogleLoginInput,db: Session = Depends(get_db)):
    print("Google login token received:", data.token)  # Debugging line
    auth_service = AuthService()
    user_info = auth_service.google_login(token=data.token, db=db)
    response = JSONResponse(
        content={
            "access_token": user_info["access_token"],
        },
        status_code=200
    )
    response.set_cookie(key="refresh_token", value=user_info["refresh_token"], httponly=True, samesite="lax",secure=True, max_age=REFRESH_TOKEN_EXPIRY)
    response.set_cookie(key="access_token", value=user_info["access_token"], httponly=True, samesite="lax",secure=True, max_age=ACCESS_TOKEN_EXPIRY)
    return response

@auth_router.post('/signup')
def signup(form:CreateUser, db:Session = Depends(get_db)):
    user_service = UserService()
    return user_service.create_user(user=form, db=db)

@auth_router.get('/me')
def me(refresh_token: Optional[str] = Cookie(default=None), db:Session=Depends(get_db)):
    print("token===", refresh_token)
    auth_service = AuthService()
    user_info = auth_service.refresh_token(refresh_token=refresh_token, db=db)
    response = JSONResponse(
        content={
            "access_token": user_info["access_token"],
        },
        status_code=200
    )
    response.set_cookie(key="refresh_token", value=user_info["refresh_token"], httponly=True, secure=True, samesite="lax", max_age=REFRESH_TOKEN_EXPIRY)
    response.set_cookie(key="access_token", value=user_info["access_token"],  httponly=True,secure=True, samesite="lax", max_age=ACCESS_TOKEN_EXPIRY)
    print('response ', response)
    return response