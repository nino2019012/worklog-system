from app.schemas.user import UserCreate
from app import models

from sqlmodel import Session


def create_user(user: UserCreate, session: Session):
    #hashed_password = hash_password(user.password)
    db_user = models.User(
        name=user.name,
        phone_number=user.phone_number,
        hashed_password=user.password, #해싱 필요
        role=user.role
        #role api에서 기입되는 게 아니라 서버에서 기입되게 해야함
    )

    session.add(db_user)
    session.commit()
    session.refresh(db_user)

    return db_user