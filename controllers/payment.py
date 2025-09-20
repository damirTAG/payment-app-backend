from sqlalchemy.orm import Session
from models.order import Order, OrderStatus
from services.stripe_service import StripeService

class PaymentController:
    
    @staticmethod
    def create_payment_intent(order_id: int, db: Session):
        order = db.query(Order).filter(Order.id == order_id).first()
        if not order:
            raise ValueError("Order not found")
        
        if order.status != OrderStatus.pending:
            raise ValueError("Order is not in pending status")

        metadata = {
            "order_id": str(order.id),
            "user_id": str(order.user_id)
        }
        
        payment_intent = StripeService.create_payment_intent(
            amount=order.amount,
            currency=order.currency,
            metadata=metadata
        )
        
        order.stripe_payment_intent_id = payment_intent["payment_intent_id"]
        db.commit()
        
        return payment_intent