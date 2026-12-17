from fastapi import FastAPI, HTTPException

from user_api.repository import (
    DuplicateEmailError,
    InMemoryUserRepository,
    UserNotFoundError,
)
from user_api.schemas import UserCreate, UserOut, UserUpdate

app = FastAPI(title="Users API")
repo = InMemoryUserRepository()


@app.post("/api/v1/users", response_model=UserOut, status_code=201)
def create_user(payload: UserCreate) -> UserOut:
    try:
        user = repo.create(payload.name, payload.email)
    except DuplicateEmailError:
        raise HTTPException(status_code=409, detail="email already exists")
    return UserOut(**user.__dict__)


@app.get("/api/v1/users", response_model=list[UserOut])
def list_users() -> list[UserOut]:
    return [UserOut(**u.__dict__) for u in repo.list()]


@app.get("/api/v1/users/{user_id}", response_model=UserOut)
def get_user(user_id: str) -> UserOut:
    user = repo.get(user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="user not found")
    return UserOut(**user.__dict__)


@app.patch("/api/v1/users/{user_id}", response_model=UserOut)
def update_user(user_id: str, payload: UserUpdate) -> UserOut:
    if payload.name is None and payload.email is None:
        raise HTTPException(status_code=422, detail="empty patch")
    try:
        user = repo.update(user_id, payload.name, payload.email)
    except UserNotFoundError:
        raise HTTPException(status_code=404, detail="user not found")
    except DuplicateEmailError:
        raise HTTPException(status_code=409, detail="email already exists")
    return UserOut(**user.__dict__)


@app.delete("/api/v1/users/{user_id}", status_code=204)
def delete_user(user_id: str) -> None:
    try:
        repo.delete(user_id)
    except UserNotFoundError:
        raise HTTPException(status_code=404, detail="user not found")