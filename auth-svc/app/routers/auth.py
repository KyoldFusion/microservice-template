from fastapi import APIRouter, Depends, HTTPException
from passlib.context import CryptContext
from sqlalchemy.orm import Session
from sqlalchemy import select

from ..config.db import get_db
from ..models.Models import User
from ..security import verify_pw, mint_token
from ..schemas.auth import LoginIn, LoginOut, RegisterIn, RegisterOut
import bcrypt

router = APIRouter(prefix="/auth", tags=["auth"])
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


@router.post("/login", response_model=LoginOut)
def login(payload: LoginIn, db: Session = Depends(get_db)):
    email = str(payload.email).lower()

    # Find user
    u = db.scalar(select(User).where(User.email == email))
    if not u or not verify_pw(payload.password, u.password_hash):
        # Don't reveal which part failed
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = mint_token(sub=str(u.id), email=email, roles=u.roles)
    return LoginOut(accessToken=token, sub=str(u.id))


@router.post("/register", response_model=RegisterOut, status_code=201)
def register(data: RegisterIn, db: Session = Depends(get_db)):
    email = str(data.email.lower())

    exists = db.scalar(select(User).where(User.email == email))

    if exists:
        raise HTTPException(status_code=409, detail="Email already registered")

    hashed_pw = pwd_context.hash(data.password)

    # 3. create user object
    new_user = User(email=data.email, password_hash=hashed_pw)

    # 4. save to db
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    # 5. return response (id + email only)
    return RegisterOut(id=str(new_user.id), email=new_user.email)
