from datetime import datetime, time

from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.category import Category
from app.models.inventory import Inventory
from app.models.order import Order
from app.models.product import Product
from app.models.user import User


def get_admin_dashboard(db: Session):
    total_customers = (
        db.query(func.count(User.id))
        .filter(User.role == "Customer")
        .scalar()
        or 0
    )

    total_staff = (
        db.query(func.count(User.id))
        .filter(User.role == "Staff")
        .scalar()
        or 0
    )

    total_products = (
        db.query(func.count(Product.id))
        .scalar()
        or 0
    )

    total_categories = (
        db.query(func.count(Category.id))
        .scalar()
        or 0
    )

    total_orders = (
        db.query(func.count(Order.id))
        .scalar()
        or 0
    )

    pending_orders = (
        db.query(func.count(Order.id))
        .filter(Order.status == "Pending")
        .scalar()
        or 0
    )

    completed_orders = (
        db.query(func.count(Order.id))
        .filter(Order.status == "Delivered")
        .scalar()
        or 0
    )

    cancelled_orders = (
        db.query(func.count(Order.id))
        .filter(Order.status == "Cancelled")
        .scalar()
        or 0
    )

    low_stock_products = (
        db.query(func.count(Inventory.id))
        .filter(
            Inventory.current_stock
            <= Inventory.minimum_stock_level
        )
        .scalar()
        or 0
    )

    total_revenue = (
        db.query(func.coalesce(func.sum(Order.total_amount), 0))
        .filter(Order.status == "Delivered")
        .scalar()
    )

    return {
        "total_customers": total_customers,
        "total_staff": total_staff,
        "total_products": total_products,
        "total_categories": total_categories,
        "total_orders": total_orders,
        "pending_orders": pending_orders,
        "completed_orders": completed_orders,
        "cancelled_orders": cancelled_orders,
        "low_stock_products": low_stock_products,
        "total_revenue": total_revenue,
    }


def get_staff_dashboard(db: Session):
    start_of_day = datetime.combine(
        datetime.today(),
        time.min,
    )

    total_products = (
        db.query(func.count(Product.id))
        .scalar()
        or 0
    )

    low_stock_products = (
        db.query(func.count(Inventory.id))
        .filter(
            Inventory.current_stock
            <= Inventory.minimum_stock_level
        )
        .scalar()
        or 0
    )

    todays_orders = (
        db.query(func.count(Order.id))
        .filter(Order.order_date >= start_of_day)
        .scalar()
        or 0
    )

    pending_orders = (
        db.query(func.count(Order.id))
        .filter(Order.status == "Pending")
        .scalar()
        or 0
    )

    completed_orders = (
        db.query(func.count(Order.id))
        .filter(Order.status == "Delivered")
        .scalar()
        or 0
    )

    return {
        "total_products": total_products,
        "low_stock_products": low_stock_products,
        "todays_orders": todays_orders,
        "pending_orders": pending_orders,
        "completed_orders": completed_orders,
    }


def get_customer_dashboard(
    db: Session,
    customer_id: int,
):
    total_orders = (
        db.query(func.count(Order.id))
        .filter(Order.customer_id == customer_id)
        .scalar()
        or 0
    )

    pending_orders = (
        db.query(func.count(Order.id))
        .filter(
            Order.customer_id == customer_id,
            Order.status == "Pending",
        )
        .scalar()
        or 0
    )

    completed_orders = (
        db.query(func.count(Order.id))
        .filter(
            Order.customer_id == customer_id,
            Order.status == "Delivered",
        )
        .scalar()
        or 0
    )

    cancelled_orders = (
        db.query(func.count(Order.id))
        .filter(
            Order.customer_id == customer_id,
            Order.status == "Cancelled",
        )
        .scalar()
        or 0
    )

    total_amount_spent = (
        db.query(
            func.coalesce(
                func.sum(Order.total_amount),
                0,
            )
        )
        .filter(
            Order.customer_id == customer_id,
            Order.status == "Delivered",
        )
        .scalar()
    )

    return {
        "total_orders": total_orders,
        "pending_orders": pending_orders,
        "completed_orders": completed_orders,
        "cancelled_orders": cancelled_orders,
        "total_amount_spent": total_amount_spent,
    }