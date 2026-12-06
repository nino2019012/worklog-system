from fastapi.testclient import TestClient
from app import models
from app.core.security import verify_password

from sqlmodel import Session, select

def test_signup(client: TestClient, session: Session):
    print("client:", client)
    response = client.post(
        "/users/",
        json={
            "name": "이승욱",
            "phone_number": "01012345678",
            "password": "1234",
            "role": "owner"
        }
    )

    data = response.json()

    assert response.status_code == 200
    assert data["id"] == 1
    assert data["name"] == "이승욱"

    assert "password" not in data
    assert "hashed_password" not in data

    #db
    statement = select(models.User).where(
        models.User.phone_number == "01012345678"
    )
    db_user = session.exec(statement).one()

    assert db_user.hashed_password != "1234"
    assert verify_password("1234", db_user.hashed_password)
    assert not verify_password("wrong_password", db_user.hashed_password)