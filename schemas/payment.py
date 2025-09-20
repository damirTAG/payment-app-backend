from pydantic import BaseModel
from typing import Optional

class PaymentIntentCreate(BaseModel):
    order_id: int
    
class PaymentIntentResponse(BaseModel):
    client_secret: str
    payment_intent_id: str

class PaymentMethodResponse(BaseModel):
    id: int
    provider: str
    card_last4: Optional[str]
    card_brand: Optional[str]
    exp_month: Optional[int]
    exp_year: Optional[int]
    is_active: bool
    
    class Config:
        from_attributes = True