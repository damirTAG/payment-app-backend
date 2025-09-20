from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from repo.database import get_db
from schemas.payment import PaymentIntentCreate, PaymentIntentResponse
from controllers.payment import PaymentController

router = APIRouter(prefix="/payments", tags=["payments"])

@router.post("/create-intent", response_model=PaymentIntentResponse)
def create_payment_intent(
    payment_data: PaymentIntentCreate, 
    db: Session = Depends(get_db)
):
    try:
        intent = PaymentController.create_payment_intent(payment_data.order_id, db)
        return intent
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Payment processing error: {str(e)}")