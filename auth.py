
import os
from datetime import datetime, timedelta, timezone

import jwt

from dotenv import load_dotenv
from pwdlib import PasswordHash
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from database import get_db
from models import UserModel


load_dotenv()

SECRET_KEY = os.environ["JWT_SECRET_KEY"]
ALGORITHM = "HS256"
EXPIRE_MINUTES = int(os.environ["JWT_EXPIRE_MINUTES"])

if len(SECRET_KEY) < 32 or EXPIRE_MINUTES <= 0:
    raise ValueError("Invalid JWT configuration")

password_hasher = PasswordHash.recommended()

security = HTTPBearer(auto_error=False)


# Hash password
def hash_password(password: str):
    return password_hasher.hash(password)


# Verify password
def verify_password(password: str, password_hash: str):
    return password_hasher.verify(password, password_hash)


# Create JWT
def create_access_token(user_id: int):

    expire = datetime.now(timezone.utc) + timedelta(
        minutes=EXPIRE_MINUTES
    )

    payload = {
        "sub": str(user_id),
        "exp": expire
    }

    return jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM
    )


# Identify current user
def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):

    error = HTTPException(
        status_code=401,
        detail="Invalid or expired token",
        headers={"WWW-Authenticate": "Bearer"}
    )

    if credentials is None:
        raise error

    token = credentials.credentials

    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM],
            options={"require": ["sub", "exp"]}
        )

        user_id = int(payload["sub"])

    except (jwt.InvalidTokenError, ValueError, TypeError):
        raise error

    user = db.get(UserModel, user_id)

    if user is None or user.password_hash is None:
        raise error

    return user
