import os
from pathlib import Path

import pytest
from dotenv import load_dotenv
from sqlmodel import create_engine, Session, SQLModel
from fastapi.testclient import TestClient

from app.dependencies import get_session
from app.main import app

# 테스트 DB 설정
BASE_DIR = Path(__file__).parent.parent
ENV_FILE = BASE_DIR/ ".env"

load_dotenv(ENV_FILE)

TEST_DATABASE_URL = os.getenv("TEST_DATABASE_URL")

if TEST_DATABASE_URL is None:
    raise ValueError("TEST_DATABASE_URL이 설정되지 않았습니다.")

test_engine = create_engine(TEST_DATABASE_URL, echo=False)

# FastAPI TextClient
@pytest.fixture(name="session")
def session_fixture():
    SQLModel.metadata.drop_all(test_engine)
    SQLModel.metadata.create_all(test_engine)

    with Session(test_engine) as session:
        yield session

    SQLModel.metadata.drop_all(test_engine)

@pytest.fixture(name="client")
def client_fixture(session: Session):
    print("1. client_fixture 진입")

    def get_session_override():
        yield session

    app.dependency_overrides[get_session] = get_session_override

    try:
        print("2. TestClient 생성 직전")
        with TestClient(app) as client:
            print("3. testclient 객체", client)
            yield client
    finally:
        print("4. fixture 종료")
        app.dependency_overrides.pop(get_session, None)