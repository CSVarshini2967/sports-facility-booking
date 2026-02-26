from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
import os

load_dotenv() #reads .env file and loads database and secretkey

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL)# engine is the actual connection to your postgresql database
#creates database sessions
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
#base class that all the models inherit from
Base = declarative_base()

def get_db():
    db = SessionLocal()#creates a db session
    try:
        yield db #borrowing db to whoever need it
    finally:
        db.close()
