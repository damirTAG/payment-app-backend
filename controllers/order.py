from sqlalchemy.orm import Session
from models.order import Order
from schemas.order import OrderCreate

class OrderController:
    
    @staticmethod
    def create_order(order: OrderCreate, db: Session) -> Order:
        db_order = Order(
            user_id=order.user_id,
            amount=order.amount,
            currency=order.currency
        )
        db.add(db_order)
        db.commit()
        db.refresh(db_order)
        return db_order
    
    @staticmethod
    def get_order(order_id: int, db: Session) -> Order:
        order = db.query(Order).filter(Order.id == order_id).first()
        if not order:
            raise ValueError("Order not found")
        return order