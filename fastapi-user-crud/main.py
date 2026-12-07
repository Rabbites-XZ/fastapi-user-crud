
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="User CRUD API")

# In-memory storage
users = {}
next_id = 1


# User data model
class User(BaseModel):
    name: str
    email: str


# CREATE
@app.post("/users", status_code=201)
async def create_user(user: User):
    global next_id

    user_id = next_id

    users[user_id] = {
        "id": user_id,
        "name": user.name,
        "email": user.email
    }

    next_id += 1

    return users[user_id]


# READ
@app.get("/users/{user_id}")
async def get_user(user_id: int):
    if user_id not in users:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return users[user_id]


# UPDATE
@app.put("/users/{user_id}")
async def update_user(user_id: int, user: User):
    if user_id not in users:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    users[user_id] = {
        "id": user_id,
        "name": user.name,
        "email": user.email
    }

    return users[user_id]


# DELETE
@app.delete("/users/{user_id}")
async def delete_user(user_id: int):
    if user_id not in users:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    del users[user_id]

    return {"message": "User deleted successfully"}
