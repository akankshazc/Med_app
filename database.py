from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

username = 'postgres'
password = 'akanksha123'
host = 'localhost'
port = '5432'
database = 'MedApp_Users'

DATABASE_URL = f"postgresql://{username}:{password}@{host}:{port}/{database}"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
