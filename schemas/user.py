from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import List
from schemas.order import OrderResponse
from schemas.payment import PaymentMethodResponse

class UserBase(BaseModel):
    email: EmailStr

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

class UserWithDetails(UserResponse):
    orders: List["OrderResponse"] = []
    payment_methods: List["PaymentMethodResponse"] = []