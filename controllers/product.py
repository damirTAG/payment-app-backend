from sqlalchemy.orm import Session
from models import Subscription, SubscriptionStatus
from datetime import datetime

def create_subscription(db: Session, user_id: int, stripe_subscription_id: str, plan_name: str, period_end: datetime):
    sub = Subscription(
        user_id=user_id,
        stripe_subscription_id=stripe_subscription_id,
        plan_name=plan_name,
        status=SubscriptionStatus.active.value,
        current_period_end=period_end
    )
    db.add(sub)
    db.commit()
    db.refresh(sub)
    return sub


def get_subscriptions_by_user(db: Session, user_id: int):
    return db.query(Subscription).filter(Subscription.user_id == user_id).all()


def update_subscription_status(db: Session, subscription_id: int, status: SubscriptionStatus):
    sub = db.query(Subscription).filter(Subscription.id == subscription_id).first()
    if sub:
        sub.status = status.value
        db.commit()
        db.refresh(sub)
    return sub
