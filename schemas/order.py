from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from models.order import OrderStatus

class OrderBase(BaseModel):
    amount: float
    currency: str = "usd"

class OrderCreate(OrderBase):
    user_id: int

class OrderResponse(OrderBase):
    id: int
    user_id: int
    status: OrderStatus
    stripe_payment_intent_id: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True