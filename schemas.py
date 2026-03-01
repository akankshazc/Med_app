
# Import Pydantic's BaseModel for data validation and EmailStr for email validation
from pydantic import BaseModel, EmailStr
from typing import Optional


# Schema for data received during user signup
class UserCreate(BaseModel):
    first_name: str  # User's first name
    last_name: str   # User's last name
    sex: str         # User's gender/sex
    email: EmailStr  # User's email address
    password: str    # User's password (plain text, will be hashed)

# Data received during login


# Schema for data received during user login
class UserLogin(BaseModel):
    email: EmailStr  # User's email address
    password: str    # User's password

# Data returned in responses (no password)


# Schema for data returned in responses (excluding password)
class UserOut(BaseModel):
    id: int          # User's unique ID
    email: EmailStr  # User's email address

    class Config:
        orm_mode = True  # Enable ORM mode for compatibility with SQLAlchemy models


# Schema for JWT token response
class Token(BaseModel):
    access_token: str  # JWT access token
    token_type: str    # Token type (e.g., 'bearer')


# Schema for token payload data
class TokenData(BaseModel):
    id: Optional[str] = None  # User ID extracted from token (optional)
