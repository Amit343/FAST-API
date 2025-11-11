from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from schemas.user import UserResponse, UserCreate
from crud.user import create_user,get_all_users
from database import get_db

router = APIRouter(prefix="/users", tags=["users"])

@router.post("/", response_model=UserResponse)
def create_new_user(user: UserCreate, db: Session = Depends(get_db)):
    return UserResponse.model_validate(create_user(db, user))

@router.get("/list", response_model=list[UserResponse])
def get_all_users_route(db: Session = Depends(get_db)):
    return [UserResponse.model_validate(u) for u in get_all_users(db)]
