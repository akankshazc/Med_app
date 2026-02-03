from fastapi import FastAPI, Request, Depends, status, HTTPException
from fastapi.templating import Jinja2Templates
from database import get_db
from models import User
from sqlalchemy.orm import Session
from utils import hash
from schemas import UserCreate, UserOut

app = FastAPI()

templates = Jinja2Templates(directory="templates")


@app.get("/", name="home")
def home(request: Request):
    return templates.TemplateResponse(request, "home.html", {"title": "Home"})


@app.get("/test-db")
def test_db(db: Session = Depends(get_db)):
    return db.query(User).first()


@app.post("/create-test-user")
def create(db: Session = Depends(get_db)):
    hashed = hash('abc')
    u = User(id=1, first_name="test", last_name="test",
             sex='F', email="test@test.com",
             password_hashed=hashed)
    db.add(u)
    db.commit()
    return u


@app.post("/signup", status_code=status.HTTP_201_CREATED, response_model=UserOut)
def signup(user: UserCreate, db: Session = Depends(get_db)):

    # hash the password
    hashed_password = hash(user.password)
    user.password = hashed_password

    new_user = User(**user.model_dump())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


@app.get('/{id}', response_model=UserOut)
def get_user(id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"User with id {id} does not exist")
    return user
