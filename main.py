from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from database import Base, engine, SessionLocal
from models import User
from schemas import UserCreate, UserOut, Token
from auth import hash_password, verify_password, create_access_token
from fastapi import File, UploadFile, HTTPException
from classifier import classify_image

Base.metadata.create_all(bind=engine)

app = FastAPI()


# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# SIGN UP
@app.post("/signup", response_model=UserOut)
def signup(user: UserCreate, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.email == user.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    hashed_pw = hash_password(user.password)
    new_user = User(email=user.email, full_name=user.full_name, hashed_password=hashed_pw)

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


# LOGIN
@app.post("/login", response_model=Token)
def login(form: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == form.username).first()

    if not user or not verify_password(form.password, user.hashed_password):
        raise HTTPException(status_code=400, detail="Invalid email or password")

    token = create_access_token({"sub": user.email})
    return {"access_token": token, "token_type": "bearer"}


@app.get("/")
def read_root():
    return {"message": "Auth API running!"}


@app.post("/classify")
def classify(file: UploadFile = File(...)):
    return "hi"
    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="File must be an image")
    
    prediction = classify_image(file.file)
    predictions = prediction["predictions"]
    return "hi"
    classes = [pred["class"] for pred in predictions]
    if "PAPER" in classes:
        return 1
    if( "bottle" in classes) or( "plastic" in classes):
        return 2
    return 0
    
    

