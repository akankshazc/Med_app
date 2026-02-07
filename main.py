from fastapi import FastAPI, Request, Depends, status, HTTPException, Response
from fastapi.templating import Jinja2Templates
from fastapi.security.oauth2 import OAuth2PasswordRequestForm
from database import get_db
from models import User
from sqlalchemy.orm import Session
from utils import hash, verify
from schemas import UserCreate, UserOut, Token
from oauth2 import create_access_token

app = FastAPI()

templates = Jinja2Templates(directory="templates")


@app.get("/", name="home")
def home(request: Request):
    return templates.TemplateResponse(request, "home.html", {"title": "Home", "request": request})


@app.get("/signup")
def signup_page(request: Request):
    return templates.TemplateResponse("signup.html", {"title": "Sign Up", "request": request})


@app.post("/signup", status_code=status.HTTP_201_CREATED, response_model=UserOut)
def signup(user: UserCreate, db: Session = Depends(get_db)):

    # hash the password
    hashed_password = hash(user.password)
    user.password = hashed_password

    new_user = User(email=user.email,
                    password_hashed=user.password,
                    first_name=user.first_name,
                    last_name=user.last_name,
                    sex=user.sex)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


@app.get("/login")
def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"title": "Log In", "request": request})


@app.post('/login', response_model=Token)
def login(user_credentials: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):

    user = db.query(User).filter(
        User.email == user_credentials.username
    ).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, detail=f"Invalid Credentials"
        )

    if not verify(user_credentials.password, user.password_hashed):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, detail=f"Invalid Credentials"
        )

    # create a token
    access_token = create_access_token(data={"user_id": user.id})

    # return a token
    return {"access_token": access_token, "token_type": "bearer"}


@app.get('/{id}', response_model=UserOut)
def get_user(id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"User with id {id} does not exist")
    return user
