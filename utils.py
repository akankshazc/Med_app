
# Import CryptContext from passlib for password hashing and verification
from passlib.context import CryptContext


# Create a CryptContext for handling password hashing using bcrypt
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


# Hash a plain text password
def hash(password: str):
    return pwd_context.hash(password)


# Verify a plain text password against a hashed password
def verify(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)
