from typing import Generator
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from app.orders.infrastructure.database import SessionLocal
from app.orders.infrastructure.repositories.user_repository import UserRepository
from app.orders.domain.models.user import User
from app.orders.infrastructure.security import decode_access_token


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")


def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
) -> User:
    try:
        user_id = decode_access_token(token)
    except ValueError:
        raise HTTPException(status_code=401, detail="Invalid or expired token.")

    user_repository = UserRepository(db)
    # user = user_repository.get_by_id("7f366f92-8379-45c9-bf5e-8507026bbf12")
    user = user_repository.get_by_id(user_id)
    
    if user is None:
        raise HTTPException(status_code=401, detail="System user not found.")

    return user