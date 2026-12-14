
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from database import get_db
from models import UserModel

from schemas import (
    UserRegister,
    UserLogin,
    UserUpdate,
    UserResponse,
    TokenResponse
)

from auth import (
    hash_password,
    verify_password,
    create_access_token,
    get_current_user
)


app = FastAPI(title="User Authentication API")


# REGISTER
@app.post(
    "/register",
    status_code=201,
    response_model=UserResponse
)
def register(user: UserRegister, db: Session = Depends(get_db)):

    new_user = UserModel(
        name=user.name,
        email=user.email,
        password_hash=hash_password(user.password)
    )

    db.add(new_user)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Email already registered"
        )

    db.refresh(new_user)

    return new_user


# LOGIN
@app.post("/login", response_model=TokenResponse)
def login(user: UserLogin, db: Session = Depends(get_db)):

    existing_user = db.query(UserModel).filter(
        UserModel.email == user.email
    ).first()

    if (
        existing_user is None
        or existing_user.password_hash is None
        or not verify_password(
            user.password,
            existing_user.password_hash
        )
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"}
        )

    token = create_access_token(existing_user.id)

    return {
        "access_token": token,
        "token_type": "bearer"
    }


# READ CURRENT USER
@app.get("/users/me", response_model=UserResponse)
def get_me(
    current_user: UserModel = Depends(get_current_user)
):
    return current_user


# UPDATE CURRENT USER
@app.put("/users/me", response_model=UserResponse)
def update_me(
    user: UserUpdate,
    current_user: UserModel = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    current_user.name = user.name
    current_user.email = user.email

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Email already registered"
        )

    db.refresh(current_user)

    return current_user


# DELETE CURRENT USER
@app.delete("/users/me")
def delete_me(
    current_user: UserModel = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    db.delete(current_user)
    db.commit()

    return {"message": "User deleted successfully"}
