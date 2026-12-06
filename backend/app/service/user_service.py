from app.schemas.user import UserCreate
from app import models
from app.core.security import get_password_hash

from sqlmodel import Session, select

def get_db_user(session: Session, phone_number: str):
    statement = select(models.User).where(models.User.phone_number == phone_number)
    return session.exec(statement).first()

def get_db_user_by_id(session: Session, user_id: int):
    return session.get(models.User, user_id)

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