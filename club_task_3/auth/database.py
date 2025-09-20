from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

db_url = "sqlite:///./auth_demo.db"

engine= create_engine(db_url, connect_args={"check_same_thread": False})           # Creates engine that knows how to talk to the database
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)        # Everytime you call, you get a new session
Base = declarative_base()                                                          # Base class for all models

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()