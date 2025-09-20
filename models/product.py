from enum import Enum
from sqlalchemy import (
    Column, Integer, String, DateTime, Enum as SQLEnum, ForeignKey
)
from sqlalchemy.orm import relationship
from repo.database import Base


class SubscriptionStatus(Enum):
    active = "active"
    canceled = "canceled"
    past_due = "past_due"


class Subscription(Base):
    __tablename__ = "subscriptions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    stripe_subscription_id = Column(String, nullable=False)
    plan_name = Column(String, nullable=False)
    status = Column(SQLEnum(SubscriptionStatus), default=SubscriptionStatus.active)
    current_period_end = Column(DateTime)

    user = relationship("User", back_populates="subscriptions")
