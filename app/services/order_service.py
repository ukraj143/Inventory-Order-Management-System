from typing import Optional
from decimal import Decimal

from sqlalchemy.orm import Session

from app.models.order import Order
from app.models.order_item import OrderItem
from app.repositories.inventory_repository import (
    get_inventory_by_product_id,
)
from app.repositories.order_repository import (
    create_order,
    get_all_orders,
    get_customer_orders,
    get_order_by_id,
    update_order,
)
from app.repositories.product_repository import get_product_by_id


VALID_TRANSITIONS = {
    "Pending": {"Confirmed", "Cancelled"},
    "Confirmed": {"Shipped", "Cancelled"},
    "Shipped": {"Delivered"},
    "Delivered": set(),
    "Cancelled": set(),
}


def create_order_service(
    db: Session,
    customer_id: int,
    items: list,
):
    if not items:
        raise ValueError("Order must contain at least one item")

    order = Order(
        customer_id=customer_id,
        total_amount=Decimal("0.00"),
        status="Pending",
    )

    db.add(order)
    db.flush()

    total = Decimal("0.00")

    for item in items:
        product = get_product_by_id(
            db,
            item.product_id,
        )

        if not product:
            raise ValueError(
                f"Product {item.product_id} not found"
            )

        if not product.status:
            raise ValueError(
                f"Product {product.name} is inactive"
            )

        if item.quantity <= 0:
            raise ValueError(
                "Quantity must be greater than zero"
            )

        inventory = get_inventory_by_product_id(
            db,
            item.product_id,
        )

        if not inventory:
            raise ValueError(
                f"Inventory not found for {product.name}"
            )

        if inventory.current_stock < item.quantity:
            raise ValueError(
                f"Insufficient stock for {product.name}"
            )

        subtotal = (
            product.price * item.quantity
        )

        order_item = OrderItem(
            order_id=order.id,
            product_id=product.id,
            quantity=item.quantity,
            unit_price=product.price,
            subtotal=subtotal,
        )

        db.add(order_item)

        inventory.current_stock -= item.quantity
        product.stock_quantity = inventory.current_stock

        total += subtotal

    order.total_amount = total

    db.flush()
    db.refresh(order)

    return order


def get_order(
    db: Session,
    order_id: int,
):
    order = get_order_by_id(db, order_id)

    if not order:
        raise ValueError("Order not found")

    return order


def get_customer_order_history(
    db: Session,
    customer_id: int,
    skip: int = 0,
    limit: int = 100,
):
    return get_customer_orders(
        db,
        customer_id,
        skip,
        limit,
    )


def get_orders(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    status: Optional[str] = None,
):
    return get_all_orders(
        db,
        skip,
        limit,
        status,
    )


def change_order_status(
    db: Session,
    order_id: int,
    new_status: str,
):
    order = get_order(db, order_id)

    if new_status not in {
        "Pending",
        "Confirmed",
        "Shipped",
        "Delivered",
        "Cancelled",
    }:
        raise ValueError("Invalid order status")

    allowed = VALID_TRANSITIONS.get(
        order.status,
        set(),
    )

    if new_status not in allowed:
        raise ValueError(
            f"Invalid transition: "
            f"{order.status} -> {new_status}"
        )

    order.status = new_status

    db.flush()
    db.refresh(order)

    return order


def cancel_customer_order(
    db: Session,
    order_id: int,
    customer_id: int,
):
    order = get_order(db, order_id)

    if order.customer_id != customer_id:
        raise ValueError(
            "You can only cancel your own orders"
        )

    if order.status not in {
        "Pending",
        "Confirmed",
    }:
        raise ValueError(
            "This order cannot be cancelled"
        )

    for item in order.items:
        inventory = get_inventory_by_product_id(
            db,
            item.product_id,
        )

        product = get_product_by_id(
            db,
            item.product_id,
        )

        if inventory:
            inventory.current_stock += item.quantity

        if product:
            product.stock_quantity += item.quantity

    order.status = "Cancelled"

    db.flush()
    db.refresh(order)

    return order
