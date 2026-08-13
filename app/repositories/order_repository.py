from typing import Optional
from sqlalchemy.orm import Session

from app.models.order import Order


def get_order_by_id(db: Session, order_id: int):
    return (
        db.query(Order)
        .filter(Order.id == order_id)
        .first()
    )


def get_customer_orders(
    db: Session,
    customer_id: int,
    skip: int = 0,
    limit: int = 100
):
    return (
        db.query(Order)
        .filter(Order.customer_id == customer_id)
        .order_by(Order.order_date.desc())
        .offset(skip)
        .limit(limit)
        .all()
    )


def get_all_orders(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    status: Optional[str] = None
):
    query = db.query(Order)

    if status:
        query = query.filter(
            Order.status == status
        )

    return (
        query
        .order_by(Order.order_date.desc())
        .offset(skip)
        .limit(limit)
        .all()
    )


def create_order(db: Session, order: Order):
    db.add(order)
    db.flush()
    db.refresh(order)
    return order


def update_order(db: Session, order: Order):
    db.add(order)
    db.flush()
    db.refresh(order)
    return order
