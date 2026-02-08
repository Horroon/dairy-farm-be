from fastapi import HTTPException, status
from datetime import datetime, timedelta, timezone
from typing import Optional
import os
from passlib.context import CryptContext
from utils import verify_google_id_token
from jwt import ExpiredSignatureError, InvalidTokenError
from sqlalchemy.orm import Session
from utils.jwt import create_access_token, create_refresh_token
from jose import jwt
from models import User, RefreshToken, user_roles, Role 
import time

REFRESH_TOKEN_EXPIRY = int(os.getenv("JWT_REFRESH_TOKEN_EXPIRE_TIME", 300))

class AuthService:
	def __init__(self, secret_key: Optional[str] = None, algorithm: Optional[str] = None):
		self._secret_key = secret_key or os.getenv("JWT_TOKEN_SECRET_KEY")
		self._algo = algorithm or os.getenv("JWT_ALGO", "HS256")
		self._pwd_ctx = CryptContext(schemes=["argon2"], deprecated="auto")

	def hash_password(self, password: str) -> str:
		return self._pwd_ctx.hash(password)

	def verify_password(self, password: str, hashed: str) -> bool:
		try:
			return self._pwd_ctx.verify(password, hashed)
		except Exception:
			return False

	def generate_token(self, payload: dict, expires_in: int = 3600) -> str:
		body = dict(payload)
		body["exp"] = int(time.time()) + int(expires_in)
		return jwt.encode(body, self._secret_key, algorithm=self._algo)

	def verify_token(self, token: str) -> dict:
		try:
			return jwt.decode(
				token,
				self._secret_key,
				algorithms=[self._algo]
			)
		except ExpiredSignatureError:
			raise HTTPException(status_code=401, detail="Token expired")
		except InvalidTokenError:
			raise HTTPException(status_code=401, detail="Invalid token")
		
	def login(self, email: str, password: str, db: Session):
		user = db.query(User).filter(User.email == email).first()
		if not user:
			raise HTTPException(
				status_code=status.HTTP_404_NOT_FOUND,
				detail="User does not exist"
			)

		hashed = getattr(user, "password", None)
		if not hashed:
			raise HTTPException(
				status_code=status.HTTP_401_UNAUTHORIZED,
				detail="Incorrect password"
			)

		if not self.verify_password(password=password, hashed=hashed):
			raise HTTPException(
				status_code=status.HTTP_401_UNAUTHORIZED,
				detail="Incorrect password"
			)

		# Return JWT token
		return {
			"access_token": self.generate_token({"sub": str(user.id)}),
			"token_type": "bearer"
		}

	def google_login(self, token: str, db: Session):
		user_info = verify_google_id_token(token)
		if not user_info:
			raise HTTPException(status_code=401,detail="Invalid Id Token")
		db_user = db.query(User).filter(User.email == user_info.get("email")).first()
		user_role = db.query(Role).filter(Role.code=='user').first()
  
		if not user_role:
			raise HTTPException(status_code=500, detail="Default user role not found")

		if not db_user:
			# Create new user
			new_user = User(
				email=user_info.get("email"),
				name=user_info.get("name"),
				picture=user_info.get("picture"),
				password=None
			)
			new_user.roles.append(user_role)
			db.add(new_user)
			db.commit()
			db.refresh(new_user)
			db_user = new_user

		if not db_user.picture:
			db_user.picture = user_info.get("picture")
			db.commit()
			db.refresh(db_user)
  
		db.query(RefreshToken).filter(
			RefreshToken.user_id == db_user.id,
			RefreshToken.revoked == False
		).update({"revoked": True})
  
		refresh_token = RefreshToken(
			user_id=db_user.id,
			token_hash=create_refresh_token({"sub": str(db_user.id)}),
			expires_at=datetime.now(timezone.utc) + timedelta(seconds=REFRESH_TOKEN_EXPIRY)
		)
		db.add(refresh_token)
		db.commit()
		db.refresh(refresh_token)

		return {
			"access_token": create_access_token({"user": user_info}),
			"refresh_token": refresh_token.token_hash,
			"token_type": "bearer"
		}
  
	def refresh_token(self, refresh_token: str, db: Session):

			# 1️⃣ Find refresh token in DB
			db_refresh_token = (
				db.query(RefreshToken)
				.filter(RefreshToken.token_hash == refresh_token)
				.first()
			)

			if not db_refresh_token:
				raise HTTPException(status_code=401, detail="Invalid refresh token")

			# 2️⃣ Check revoked (reuse detection)
			if db_refresh_token.revoked:
				raise HTTPException(status_code=401, detail="Refresh token revoked")

			# 3️⃣ Verify JWT (signature + exp)
			decoded = self.verify_token(refresh_token)
			print("decoded ", decoded)
			user_id = int(decoded["sub"])
   
			db_user = db.query(User).filter(User.id == user_id).first()

			# 4️⃣ Revoke current refresh token
			db_refresh_token.revoked = True
			db.commit()

			# 5️⃣ Issue new refresh token
			new_refresh_token_value = create_refresh_token({"sub": str(user_id)})

			new_refresh_token = RefreshToken(
				user_id=user_id,
				token_hash=new_refresh_token_value,
				expires_at=datetime.now(timezone.utc) + timedelta(seconds=REFRESH_TOKEN_EXPIRY)
			)

			db.add(new_refresh_token)
			db.commit()
			db.refresh(new_refresh_token)

			# 6️⃣ Issue new access token
			access_token = create_access_token({"user": {"email": db_user.email, "picture": db_user.picture, "name": db_user.name}})

			return {
				"access_token": access_token,
				"refresh_token": new_refresh_token_value,
				"token_type": "bearer"
			}