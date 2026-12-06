from app.service.user_service import get_db_user
from app.core.security import DUMMY_HASH, verify_password

from sqlmodel import Session

def authenticate_user(
        session: Session,
        phone_number: int,
        password: str
):
    db_user = get_db_user(session, phone_number)
    if not db_user:
        verify_password(password, DUMMY_HASH)
        return False
    if not verify_password(password, db_user.hashed_password):
        return False
    return db_user