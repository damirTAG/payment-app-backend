import stripe
from typing import Dict, Any
from config.settings import settings
from sqlalchemy.orm import Session
from models import Order, Payment, PaymentStatus, OrderStatus

stripe.api_key = settings.STRIPE_SECRET_KEY

class StripeService:
    
    @staticmethod
    def create_payment_intent(amount: float, currency: str = "usd", metadata: Dict = None) -> Dict[str, Any]:
        try:
            intent = stripe.PaymentIntent.create(
                amount=int(amount * 100),
                currency=currency,
                metadata=metadata or {},
                automatic_payment_methods={'enabled': True}
            )
            return {
                "client_secret": intent.client_secret,
                "payment_intent_id": intent.id,
                "status": intent.status
            }
        except stripe.error.StripeError as e:
            raise Exception(f"Stripe error: {str(e)}")
    
    @staticmethod
    def handle_payment_succeeded(payment_intent_id: str, db: Session):
        order = db.query(Order).filter(Order.stripe_payment_intent_id == payment_intent_id).first()
        if order:
            order.status = OrderStatus.paid
            
            payment = Payment(
                user_id=order.user_id,
                order_id=order.id,
                stripe_payment_id=payment_intent_id,
                amount=order.amount,
                currency=order.currency,
                status=PaymentStatus.succeeded
            )
            db.add(payment)
            db.commit()
    
    @staticmethod
    def handle_payment_failed(payment_intent_id: str, db: Session):
        order = db.query(Order).filter(Order.stripe_payment_intent_id == payment_intent_id).first()
        if order:
            order.status = OrderStatus.failed
            
            payment = Payment(
                user_id=order.user_id,
                order_id=order.id,
                stripe_payment_id=payment_intent_id,
                amount=order.amount,
                currency=order.currency,
                status=PaymentStatus.failed
            )
            db.add(payment)
            db.commit()