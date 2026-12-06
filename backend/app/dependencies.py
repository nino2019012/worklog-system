from app.database import engine
from app.core.token import SECRET_KEY, ALGORITHM
from app.core.token import TokenData
from app.service.user_service import get_db_user_by_id
from app import models

from typing import Annotated

from sqlmodel import Session
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
import jwt
from jwt.exceptions import InvalidTokenError
from pydantic import ValidationError

# DB
def get_session():
    with Session(engine) as session:
        yield session

SessionDep = Annotated[Session, Depends(get_session)]


# 인증
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

async def get_current_user(
        token: Annotated[str, Depends(oauth2_scheme)],
        session: SessionDep
)-> models.User:
    
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        print("1. jwt decode 성공")

        user_id = payload.get("sub")
        print("2. sub:", user_id, type(user_id))

        if not isinstance(user_id, str) or not user_id.isdigit():
            print("3. user_id type 오류")
            raise credentials_exception
        
        token_data = TokenData(user_id=int(user_id))
        print("4. Token_data:", token_data)

    except (InvalidTokenError, ValidationError) as e:
        print("jwt 검증 실패:", type(e).__name__)
        raise credentials_exception
    
    db_user = get_db_user_by_id(session, token_data.user_id)

    if db_user is None:
        raise credentials_exception
    
    return db_user

async def get_current_active_user(
        current_user: Annotated[models.User, Depends(get_current_user)]
):
    if current_user.disabled:
        raise HTTPException(status_code=400, detail="Inactive user")
    return current_user