from fastapi import FastAPI
from api.v1 import router as user_route, auth_router
from dotenv import load_dotenv
load_dotenv()

app = FastAPI(title='FastApi Backend', version='0.0.1')

app.include_router(auth_router)    
app.include_router(user_route)

