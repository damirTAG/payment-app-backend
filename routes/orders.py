from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from repo.database import get_db
from schemas.order import OrderCreate, OrderResponse
from controllers.order import OrderController

router = APIRouter(prefix="/orders", tags=["orders"])

@router.post("/", response_model=OrderResponse)
def create_order(order: OrderCreate, db: Session = Depends(get_db)):
    try:
        db_order = OrderController.create_order(order, db)
        return db_order
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/{order_id}", response_model=OrderResponse)
def get_order(order_id: int, db: Session = Depends(get_db)):
    try:
        order = OrderController.get_order(order_id, db)
        return order
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))