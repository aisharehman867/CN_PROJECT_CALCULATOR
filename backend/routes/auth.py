import os
import jwt
import bcrypt

from datetime import datetime, timedelta, timezone
from fastapi import APIRouter, Depends, HTTPException, Response,Cookie
from pydantic import BaseModel, EmailStr
from sqlalchemy.orm import Session
from cryptography.fernet import Fernet

from backend.database import SessionLocal
from backend.models import User
from dotenv import load_dotenv

load_dotenv()

router = APIRouter()

SECRET_KEY = os.getenv("JWT_SECRET")
FERNET_KEY = os.getenv("FERNET_KEY")
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


class RegisterRequest(BaseModel):
    email: EmailStr
    password: str
    phone: str


class LoginRequest(BaseModel):
    email: EmailStr
    password: str
cipher = Fernet(FERNET_KEY.encode())


def hash_password(password):
    password_bytes = password.encode("utf-8")
    hashed = bcrypt.hashpw(password_bytes, bcrypt.gensalt())
    return hashed.decode("utf-8")


def verify_password(password, hashed_password):
    password_bytes = password.encode("utf-8")
    hashed_bytes = hashed_password.encode("utf-8")
    return bcrypt.checkpw(password_bytes, hashed_bytes)


def encrypt_phone(phone):
    encrypted = cipher.encrypt(phone.encode("utf-8"))
    return encrypted.decode("utf-8")
@router.post("/register", status_code=201)
def register(user_data: RegisterRequest, db: Session = Depends(get_db)):

    existing_user = db.query(User).filter(
        User.email == user_data.email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    new_user = User(
        email=user_data.email,
        password_hash=hash_password(user_data.password),
        role="user",
        phone_encrypted=encrypt_phone(user_data.phone)
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        "status": "success",
        "message": "User registered successfully",
        "data": {
            "id": new_user.id,
            "email": new_user.email,
            "role": new_user.role
        }
    }

@router.post("/login")
def login(user_data: LoginRequest, response: Response, db: Session = Depends(get_db)):

    user = db.query(User).filter(
        User.email == user_data.email
    ).first()

    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    if not verify_password(user_data.password, user.password_hash):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    token_data = {
        "sub": str(user.id),
        "role": user.role,
        "exp": datetime.now(timezone.utc) + timedelta(minutes=20)
    }

    token = jwt.encode(token_data, SECRET_KEY, algorithm="HS256")

    response.set_cookie(
        key="access_token",
        value=token,
        httponly=True,
        secure=os.getenv("COOKIE_SECURE", "false").lower() == "true",
        samesite="strict",
        max_age=1200
    )

    return {
        "status": "success",
        "message": "Login successful",
        "data": {
            "id": user.id,
            "email": user.email,
            "role": user.role
        }
    }

def get_current_user(access_token: str = Cookie(None), db: Session = Depends(get_db)):

    if not access_token:
        raise HTTPException(
            status_code=401,
            detail="Not logged in"
        )

    try:
        payload = jwt.decode(
            access_token,
            SECRET_KEY,
            algorithms=["HS256"]
        )

        user_id = int(payload["sub"])

    except (jwt.InvalidTokenError, KeyError, ValueError):
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )

    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        raise HTTPException(
            status_code=401,
            detail="User not found"
        )

    return user


@router.get("/me")
def get_me(current_user: User = Depends(get_current_user)):
    return {
        "status": "success",
        "message": "User information retrieved",
        "data": {
            "id": current_user.id,
            "email": current_user.email,
            "role": current_user.role,
            "phone": decrypt_phone(current_user.phone_encrypted)
        }
    }

@router.post("/logout")
def logout(response: Response):
    response.delete_cookie(
        key="access_token",
        httponly=True,
        secure=os.getenv("COOKIE_SECURE", "false").lower() == "true",
        samesite="strict"
    )

    return {
        "status": "success",
        "message": "Logout successful",
        "data": None
    }


def get_admin_user(current_user: User = Depends(get_current_user)):
    if current_user.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Admin access required"
        )

    return current_user


@router.get("/admin")
def admin_route(admin_user: User = Depends(get_admin_user)):
    return {
        "status": "success",
        "message": "Welcome Admin",
        "data": {
            "id": admin_user.id,
            "email": admin_user.email,
            "role": admin_user.role
        }
    }


class ChangePasswordRequest(BaseModel):
    current_password: str
    new_password: str


@router.post("/change-password")
def change_password(
    password_data: ChangePasswordRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if not verify_password(
        password_data.current_password,
        current_user.password_hash
    ):
        raise HTTPException(
            status_code=400,
            detail="Current password is incorrect"
        )

    if len(password_data.new_password) < 8:
        raise HTTPException(
            status_code=400,
            detail="New password must be at least 8 characters"
        )

    current_user.password_hash = hash_password(
        password_data.new_password
    )

    db.commit()

    return {
        "status": "success",
        "message": "Password changed successfully",
        "data": None
    }


def encrypt_phone(phone):
    encrypted = cipher.encrypt(phone.encode("utf-8"))
    return encrypted.decode("utf-8")
def decrypt_phone(encrypted_phone):
    decrypted = cipher.decrypt(encrypted_phone.encode("utf-8"))
    return decrypted.decode("utf-8")