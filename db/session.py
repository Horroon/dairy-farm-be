from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from .get_db_url import DATABASE_URL 


engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)
