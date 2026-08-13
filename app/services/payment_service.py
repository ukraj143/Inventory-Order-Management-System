from sqlalchemy.orm import Session

from app.models.payment import Payment
from app.repositories.order_repository import get_order_by_id
from app.repositories.payment_repository import (
    create_payment,
    get_payment_by_id,
    get_payment_by_order_id,
    update_payment,
)


def create_payment_service(
    db: Session,
    order_id: int,
    payment_method: str,
):
    order = get_order_by_id(db, order_id)

    if not order:
        raise ValueError("Order not found")

    existing_payment = get_payment_by_order_id(
        db,
        order_id,
    )

    if existing_payment:
        raise ValueError(
            "Payment already exists for this order"
        )

    if order.status == "Cancelled":
        raise ValueError(
            "Cannot make payment for cancelled order"
        )

    payment = Payment(
        order_id=order_id,
        amount=order.total_amount,
        payment_method=payment_method,
        payment_status="Paid",
    )

    return create_payment(db, payment)


def get_payment(
    db: Session,
    payment_id: int,
):
    payment = get_payment_by_id(
        db,
        payment_id,
    )

    if not payment:
        raise ValueError("Payment not found")

    return payment


def refund_payment(
    db: Session,
    payment_id: int,
):
    payment = get_payment(
        db,
        payment_id,
    )

    if payment.payment_status == "Refunded":
        raise ValueError(
            "Payment has already been refunded"
        )

    if payment.payment_status != "Paid":
        raise ValueError(
            "Only paid payments can be refunded"
        )

    payment.payment_status = "Refunded"

    db.flush()
    db.refresh(payment)

    return payment