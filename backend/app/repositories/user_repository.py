from typing import Optional

from app import db
from app.models.user import User, UserRole


class UserRepository:
    @staticmethod
    def find_by_id(user_id: int) -> Optional[User]:
        return User.query.get(user_id)

    @staticmethod
    def find_by_email(email: str) -> Optional[User]:
        return User.query.filter_by(email=email).first()

    @staticmethod
    def create(user: User) -> User:
        db.session.add(user)
        db.session.commit()
        return user

    @staticmethod
    def get_all_suppliers():
        return User.query.filter_by(role=UserRole.SUPPLIER).all()
