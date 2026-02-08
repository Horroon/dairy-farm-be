
from pydantic import BaseModel

class GoogleLoginInput(BaseModel):
    token: str