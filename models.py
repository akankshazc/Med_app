from sqlalchemy import Column, Integer, String, Date, DateTime, Boolean
from database import Base


class User(Base):
    __tablename__ = "Users"

    id = Column(Integer, primary_key=True, nullable=False)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    sex = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    password_hashed = Column(String, nullable=False)
