from google.oauth2 import id_token
from google.auth.transport import requests
from fastapi import HTTPException, status
import os

GOOGLE_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID")
print("GOOGLE_CLIENT_ID in verify_google_user:", GOOGLE_CLIENT_ID)

def verify_google_id_token(token: str):
    try:
        return id_token.verify_oauth2_token(
            token,
            requests.Request(),
            audience=GOOGLE_CLIENT_ID
        )

    except ValueError:
        # Invalid token
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid Google ID token",
        )
