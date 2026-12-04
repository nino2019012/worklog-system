from sqlmodel import SQLModel, Field, Relationship
from enum import Enum
from datetime import datetime, UTC

# user
class UserRole(str, Enum):
    사장님 = "owner"
    아르바이트생 = "worker"

class User(SQLModel, table=True):
    id: int  | None = Field(default=None, primary_key=True)
    name: str
    phone_number: str = Field(unique=True ,index=True)
    hashed_password: str
    role: UserRole
    disabled: bool = Field(default=False)

    stores: list["Store"] = Relationship(back_populates="owner")
    contracts: list["Contract"] = Relationship(back_populates="worker")

# store
class Store(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    #is_5_or_more_employee 이것은 추후 생각 후 결정
    owner_id: int = Field(foreign_key="user.id")
    #user_id만 가져올 뿐 사용자인지 근로자인지 구분할 수 없음

    owner: User = Relationship(back_populates= "stores")
    contracts: list["Contract"] = Relationship(back_populates="store")


# contract
class Contract(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    created_at: datetime = Field(
            default_factory=lambda: datetime.now(UTC)
        )
    hourly_wage: int

    store_id: int = Field(foreign_key="store.id")
    worker_id: int = Field(foreign_key="user.id")

    store: Store = Relationship(back_populates="contracts")
    worker: User = Relationship(back_populates="contracts")

    worklogs: list["Worklog"] = Relationship(back_populates="contract")

# worklog
class Worklog(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    contract_id: int = Field(foreign_key="contract.id")

    check_in: datetime = Field(
            default_factory=lambda: datetime.now(UTC)
        )
    check_out: datetime | None = None

    contract: Contract = Relationship(back_populates="worklogs")