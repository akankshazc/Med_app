
# Import necessary SQLAlchemy components for ORM model definitions
from sqlalchemy import Column, Integer, String, Date, DateTime, Boolean
from database import Base


# User model representing a user in the database
class User(Base):
    __tablename__ = "Users"  # Name of the table in the database

    # Unique user ID (Primary Key)
    id = Column(Integer, primary_key=True, nullable=False)
    first_name = Column(String, nullable=False)  # User's first name
    last_name = Column(String, nullable=False)   # User's last name
    sex = Column(String, nullable=False)         # User's gender/sex
    # User's email address (must be unique)
    email = Column(String, unique=True, nullable=False)
    # Hashed password for authentication
    password_hashed = Column(String, nullable=False)
