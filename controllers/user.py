from sqlalchemy.orm import Session
from models.user import User
from schemas.user import UserCreate
from services.auth import get_password_hash

class UserController:
    
    @staticmethod
    def create_user(user: UserCreate, db: Session) -> User:
        existing_user = db.query(User).filter(User.email == user.email).first()
        if existing_user:
            raise ValueError("User with this email already exists")

        hashed_password = get_password_hash(user.password)
        db_user = User(
            email=user.email,
            hashed_password=hashed_password
        )
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user
    
    @staticmethod
    def get_user(user_id: int, db: Session) -> User:
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            raise ValueError("User not found")
        return user