from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from repo.database import get_db
from schemas.user import UserCreate, UserResponse, UserWithDetails
from controllers.user import UserController

router = APIRouter(prefix="/users", tags=["users"])

@router.post("/", response_model=UserResponse)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    try:
        db_user = UserController.create_user(user, db)
        return db_user
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/{user_id}", response_model=UserWithDetails)
def get_user(user_id: int, db: Session = Depends(get_db)):
    try:
        user = UserController.get_user(user_id, db)
        return user
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))