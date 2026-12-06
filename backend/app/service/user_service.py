from app.schemas.user import UserCreate
from app import models
from app.core.security import get_password_hash

from sqlmodel import Session


def create_user(user: UserCreate, session: Session):
    hashed_password = get_password_hash(user.password)
    db_user = models.User(
        name=user.name,
        phone_number=user.phone_number,
        hashed_password=hashed_password,
        role=user.role
        #role api에서 기입되는 게 아니라 서버에서 기입되게 해야함
    )

    session.add(db_user)
    session.commit()
    session.refresh(db_user)

    return db_user