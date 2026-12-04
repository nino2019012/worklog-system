import os
from pathlib import Path

from dotenv import load_dotenv
from sqlmodel import create_engine

BASE_DIR = Path(__file__).resolve().parent.parent
ENV_FILE = BASE_DIR / ".env"

load_dotenv(ENV_FILE)

DATABASE_URL = os.getenv("DATABASE_URL")

if DATABASE_URL is None:
    raise ValueError("DATABASE_URL이 설정되지 않았습니다")

engine = create_engine(DATABASE_URL, echo=True)