from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from blog_api.database import get_db
from blog_api.models import User
from blog_api.schemas import UserLogin,UserCreate
from blog_api.auth import (hash_password,verify_password,create_access_token,current_user)

router = APIRouter(prefix="/users",tags=["Users"])

@router.post("/signup")
def signup(user: UserCreate,db: Session = Depends(get_db)):

    existing_user = db.query(User).filter(User.email == user.email).first()

    if existing_user:
        raise HTTPException(status_code=400,detail="email already exists")

    new_user = User(
        username=user.username,
        email=user.email,
        hashed_password=hash_password(user.password)
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        "message": "Signup successful"
    }

@router.post("/login")
def login(user: UserLogin,db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.email == user.email).first()

    if not existing_user:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    if not verify_password(user.password, existing_user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token({
        "sub": existing_user
    })

    return {
        "access-token": token,
        "token-type": "bearer"
    }

@router.get("/me")
def get_details(user: User = Depends(current_user)):
    return user