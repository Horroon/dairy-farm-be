from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer

auth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

authenticate_user = lambda: Depends(auth2_scheme)