from app.models import models
from app.database import engine

from sqlmodel import SQLModel

def create_db_and_tables():
    #print("1. 함수 실행")

    #print("2. 테이블 실행")
    SQLModel.metadata.create_all(engine)

    #print("3.테이블 생성 완료")

    #inspector = inspect(engine)
    #print("생성된 테이블:", inspector.get_table_names())

print("create_db.py 모듈 실행")
if __name__ == "__main__":
    create_db_and_tables()