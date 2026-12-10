from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from database import get_db
from models import UserModel

app = FastAPI(title="User CRUD API")


# User data model
class User(BaseModel):
    name: str
    email: str


# CREATE
@app.post("/users", status_code=201)
def create_user(user: User, db: Session = Depends(get_db)):

    new_user = UserModel(
        name=user.name,
        email=user.email
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


# READ
@app.get("/users/{user_id}")
def get_user(user_id: int, db: Session = Depends(get_db)):

    user = db.get(UserModel, user_id)

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return user


# UPDATE
@app.put("/users/{user_id}")
def update_user(
    user_id: int,
    user: User,
    db: Session = Depends(get_db)
):

    existing_user = db.get(UserModel, user_id)

    if existing_user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    existing_user.name = user.name
    existing_user.email = user.email

    db.commit()
    db.refresh(existing_user)

    return existing_user


# DELETE
@app.delete("/users/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):

    user = db.get(UserModel, user_id)

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    db.delete(user)
    db.commit()

    return {"message": "User deleted successfully"}