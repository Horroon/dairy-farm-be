from dotenv import load_dotenv
import os
import urllib.parse

load_dotenv()

DB_USER = os.getenv("DB_USER", "postgres")
DB_PASSWORD = os.getenv("DB_PASSWORD")  # REQUIRED
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME", "practice")
DB_SCHEMA = os.getenv("DB_SCHEMA", "python_fastapi")

_options = urllib.parse.quote_plus(f"-c search_path={DB_SCHEMA}")

DATABASE_URL = f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}?options={_options}"
