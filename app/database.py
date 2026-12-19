# 1. Engine – Connects SQLAlchemy to your database.
# 2. SessionLocal – Creates database sessions.
# 3. Base – Helps you create database models (tables).
# 4. get_db() – Provides a database session to your API endpoints and closes it afterward.
import psycopg2
from psycopg2.extras import RealDictCursor
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from .config import settings

SQLALCHEMY_DATABASE_URL = f'postgresql+psycopg2://{settings.database_username}:{settings.database_password}@{settings.database_hostname}:{settings.database_port}/{settings.database_name}'

engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False,autoflush=False,bind=engine)

Base = declarative_base()

def get_db(): 
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# try:
#     conn = psycopg2.connect(host='localhost',database='fastapi_new_jrny',user='postgres',password='abhay2524',cursor_factory=RealDictCursor)
#     cursor = conn.cursor()
#     print("database connection successfull!")

# except Exception as error:
#     print("connection to the database failed")
#     print("error",error)