from contextlib import asynccontextmanager
from typing import List

from fastapi import Depends, FastAPI, HTTPException, Path, status
from sqlmodel import Session, select

from database import Order, RefundCreate, Refund, create_tables, get_session


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_tables()
    yield


app = FastAPI(lifespan=lifespan)

MAX_ID = 2**31 - 1  # largest value a Postgres integer column can hold


@app.get("/")
async def root():
    return {"message": "Hello World"}


# Plain `def`, not `async def`, because these database calls block.
@app.get("/orders", response_model=List[Order])
def get_orders(session: Session = Depends(get_session)):
    return session.exec(select(Order).order_by(Order.id)).all()


@app.get("/orders/{order_id}", response_model=Order)
def get_order_by_id(
    order_id: int = Path(ge=1, le=MAX_ID),
    session: Session = Depends(get_session),
):
    order = session.get(Order, order_id)
    if order is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Order {order_id} not found",
        )
    return order

@app.post("/refunds", response_model=Refund)
def submit_refund(data: RefundCreate, session: Session = Depends(get_session)):
    order = session.get(Order, data.order_id)   
    if order is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Order {order_id} not found",
        )
    if data.amount > order.amount:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Refund is bigger than the order amount",
        )
    refund = Refund(order_id= data.order_id, amount= data.amount, reason= data.reason)
    session.add(refund)
    session.commit()
    session.refresh(refund)
    return refund