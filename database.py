import os
from datetime import datetime, timezone
from typing import Optional

from dotenv import load_dotenv
from sqlalchemy import DateTime, Numeric
from sqlmodel import Field, Session, SQLModel, create_engine

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL is not set. Copy .env.example to .env.")

engine = create_engine(DATABASE_URL)

# Exact to 2 decimal places in Postgres, a plain number in Python and JSON.
Money = Numeric(10, 2, asdecimal=False)


class Customer(SQLModel, table=True):
    __tablename__ = "customers"

    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    email: str = Field(unique=True)


class Order(SQLModel, table=True):
    __tablename__ = "orders"

    id: Optional[int] = Field(default=None, primary_key=True)
    customer_id: int = Field(foreign_key="customers.id", index=True)
    item: str
    amount: float = Field(sa_type=Money)
    status: str = "Pending"
    ordered_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        sa_type=DateTime(timezone=True),
    )


class Refund(SQLModel, table=True):
    __tablename__ = "refunds"

    id: Optional[int] = Field(default=None, primary_key=True)
    order_id: int = Field(foreign_key="orders.id", index=True)
    amount: float = Field(sa_type=Money)
    reason: str
    status: str = "Pending"

class RefundCreate(SQLModel):
    order_id: int = Field(ge=1, le=2**31 - 1)
    amount: float = Field(gt=0)
    reason: str

def create_tables():
    """Create any missing tables. Existing tables are left as they are."""
    SQLModel.metadata.create_all(engine)


def get_session():
    """Give each request its own database session."""
    with Session(engine) as session:
        yield session
