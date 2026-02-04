from pydantic import BaseModel, EmailStr
from typing import Optional

# Data received during signup


class UserCreate(BaseModel):
    first_name: str
    last_name: str
    sex: str
    email: EmailStr
    password: str

# Data received during login


class UserLogin(BaseModel):
    email: EmailStr
    password: str

# Data returned in responses (no password)


class UserOut(BaseModel):
    id: int
    email: EmailStr

    class Config:
        orm_mode = True


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    id: Optional[str] = None
