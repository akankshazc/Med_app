
# Import necessary FastAPI modules and dependencies
from fastapi import FastAPI, Request, Depends, status, HTTPException, Response
from fastapi.templating import Jinja2Templates
from fastapi.security.oauth2 import OAuth2PasswordRequestForm
from database import get_db
from models import User
from sqlalchemy.orm import Session
from utils import hash, verify
from schemas import UserCreate, UserOut, Token
from oauth2 import create_access_token


# Initialize FastAPI app
app = FastAPI()


# Set up Jinja2 templates directory
templates = Jinja2Templates(directory="templates")


# Home page route
@app.get("/", name="home")
def home(request: Request):
    return templates.TemplateResponse(request, "home.html", {"title": "Home", "request": request})


# Sign up page route (GET)
@app.get("/signup")
def signup_page(request: Request):
    return templates.TemplateResponse("signup.html", {"title": "Sign Up", "request": request})


# Sign up route (POST): Registers a new user
@app.post("/signup", status_code=status.HTTP_201_CREATED, response_model=UserOut)
def signup(user: UserCreate, db: Session = Depends(get_db)):
    # Hash the user's password before storing
    hashed_password = hash(user.password)
    user.password = hashed_password

    # Create a new User instance
    new_user = User(
        email=user.email,
        password_hashed=user.password,
        first_name=user.first_name,
        last_name=user.last_name,
        sex=user.sex
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


# Login page route (GET)
@app.get("/login")
def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"title": "Log In", "request": request})


# Login route (POST): Authenticates user and returns JWT token
@app.post('/login', response_model=Token)
def login(user_credentials: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    # Retrieve user by email (username)
    user = db.query(User).filter(
        User.email == user_credentials.username
    ).first()

    # If user does not exist, raise authentication error
    if not user:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, detail="Invalid Credentials"
        )

    # Verify the provided password
    if not verify(user_credentials.password, user.password_hashed):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, detail="Invalid Credentials"
        )

    # Create a JWT access token
    access_token = create_access_token(data={"user_id": user.id})

    # Return the access token
    return {"access_token": access_token, "token_type": "bearer"}


# Get user by ID route
@app.get('/{id}', response_model=UserOut)
def get_user(id: int, db: Session = Depends(get_db)):
    # Query the user by ID
    user = db.query(User).filter(User.id == id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {id} does not exist"
        )
    return user
