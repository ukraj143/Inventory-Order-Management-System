from sqlalchemy.orm import Session

from app.models.payment import Payment


def get_payment_by_id(db: Session, payment_id: int):
    return (
        db.query(Payment)
        .filter(Payment.id == payment_id)
        .first()
    )


def get_payment_by_order_id(
    db: Session,
    order_id: int
):
    return (
        db.query(Payment)
        .filter(Payment.order_id == order_id)
        .first()
    )


def create_payment(db: Session, payment: Payment):
    db.add(payment)
    db.flush()
    db.refresh(payment)
    return payment


def update_payment(db: Session, payment: Payment):
    db.add(payment)
    db.flush()
    db.refresh(payment)
    return payment