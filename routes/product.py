from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from repo.database import get_db
from controllers import product
from models import SubscriptionStatus
from datetime import datetime

router = APIRouter(prefix="/subscriptions", tags=["Subscriptions"])

@router.post("/")
def create_subscription(user_id: int, stripe_subscription_id: str, plan_name: str, period_end: datetime, db: Session = Depends(get_db)):
    return product.create_subscription(db, user_id, stripe_subscription_id, plan_name, period_end)

@router.get("/{user_id}")
def list_subscriptions(user_id: int, db: Session = Depends(get_db)):
    return product.get_subscriptions_by_user(db, user_id)

@router.put("/{subscription_id}")
def update_subscription(subscription_id: int, status: SubscriptionStatus, db: Session = Depends(get_db)):
    return product.update_subscription_status(db, subscription_id, status)
