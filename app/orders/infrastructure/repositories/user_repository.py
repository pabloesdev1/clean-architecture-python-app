# infrastructure/repositories/sqlalchemy_user_repository.py
import uuid
from sqlalchemy.orm import Session

from app.orders.domain.models.user import User
from app.orders.infrastructure.models import User as UserModel
from app.orders.infrastructure.mappers.mappers import user_to_domain


class UserRepository:

    def __init__(self, session: Session) -> None:
        self.session = session

    def get_by_id(self, user_id: uuid.UUID) -> User | None:
        model = self.session.get(UserModel, user_id)
        if model is None:
            return None
        return user_to_domain(model)

    def get_by_email(self, email: str) -> User | None:
        model = self.session.query(UserModel).filter_by(email=email).first()
        return user_to_domain(model) if model else None
