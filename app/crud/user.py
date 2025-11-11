from sqlalchemy.orm import Session
from schemas.user import UserCreate
from models.users import User

def create_user(db: Session, user: UserCreate):
    # Hash password in production (use bcrypt or argon2)
    fake_hashed_password = user.hashed_password + "hashed"  
    db_user = User(email=user.email, hashed_password=fake_hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_all_users(db: Session):
    return db.query(User).all()


