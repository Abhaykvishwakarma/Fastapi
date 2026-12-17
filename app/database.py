# 1. Engine – Connects SQLAlchemy to your database.
# 2. SessionLocal – Creates database sessions.
# 3. Base – Helps you create database models (tables).
# 4. get_db() – Provides a database session to your API endpoints and closes it afterward.

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

SQLALCHEMY_DATABASE_URL = 'postgresql+psycopg2://postgres:abhay2524@localhost/fastapi_new_jrny'

engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False,autoflush=False,bind=engine)

Base = declarative_base()

def get_db(): 
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()