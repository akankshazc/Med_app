
# Import necessary SQLAlchemy modules for ORM and database connection
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from config import settings


# Construct the database URL using environment variables from settings
DATABASE_URL = f"postgresql://{settings.DB_USERNAME}:{settings.DB_PASSWORD}@{settings.DB_HOST}:{settings.DB_PORT}/{settings.DB_NAME}"


# Create the SQLAlchemy engine for database connection
engine = create_engine(DATABASE_URL)


# Create a configured "SessionLocal" class for session management
SessionLocal = sessionmaker(bind=engine)


# Base class for declarative class definitions (ORM models)
Base = declarative_base()


# Dependency function to get a database session
# Ensures the session is closed after use
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
