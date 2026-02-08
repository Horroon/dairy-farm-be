import jwt
from datetime import datetime, timedelta, timezone
import os


SECRET_KEY = os.getenv("JWT_TOKEN_SECRET_KEY")
ALGORITHM = os.getenv("JWT_ALGO", "HS256")
ACCESS_TOKEN_EXPIRY = int(os.getenv("JWT_ACCESS_TOKEN_EXPIRE_TIME", 30)) 
REFRESH_TOKEN_EXPIRY = int(os.getenv("JWT_REFRESH_TOKEN_EXPIRE_TIME", 300))

def create_access_token(data: dict,):
    payload = data.copy()
    payload["exp"] = datetime.now(timezone.utc) + timedelta(seconds=ACCESS_TOKEN_EXPIRY)
    payload["type"] = "access"
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

def create_refresh_token(data: dict):
    payload = data.copy()
    payload["exp"] = datetime.now(timezone.utc) + timedelta(seconds=REFRESH_TOKEN_EXPIRY)
    payload["type"] = "refresh"
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)