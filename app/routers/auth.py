from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy import select, insert
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User
from app.schemas import UserCreate, UserOut
from app.security import hash_password, verify_password
from app.deps import get_current_user

router = APIRouter(prefix="/api/auth", tags=["auth"])

@router.post("/register", response_model=UserOut, status_code=201)
def register(data: UserCreate, request: Request, db: Session = Depends(get_db)):
    exists = db.execute(select(User.id).where(User.username == data.username)).scalar_one_or_none()
    if exists is not None:
        raise HTTPException(400, "Логин уже занят")
    user = db.execute(
        insert(User)
        .values(username=data.username, password_hash=hash_password(data.password))
        .returning(User)
    ).scalar_one()
    db.commit()
    request.session["user_id"] = user.id
    return user

@router.post("/login", response_model=UserOut)
def login(data: UserCreate, request: Request, db: Session = Depends(get_db)):
    user = db.execute(select(User).where(User.username == data.username)).scalar_one_or_none()
    if user is None or not verify_password(data.password, user.password_hash):
        raise HTTPException(401, "Неверный логин или пароль")
    request.session["user_id"] = user.id
    return user

@router.post("/logout")
def logout(request: Request):
    request.session.clear()
    return {"ok": True}

@router.get("/me", response_model=UserOut)
def me(user: User = Depends(get_current_user)):
    return user
