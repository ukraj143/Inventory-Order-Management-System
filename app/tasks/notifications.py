from sqlalchemy.orm import Session

from app.models.notification import Notification
from app.core.database import SessionLocal


def create_background_notification(
    user_id: int,
    title: str,
    message: str,
):
    """
    Background task for creating notifications.
    A separate DB session is used because the request
    session may already be closed.
    """

    db: Session = SessionLocal()

    try:
        notification = Notification(
            user_id=user_id,
            title=title,
            message=message,
            is_read=False,
        )

        db.add(notification)
        db.commit()

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


def order_created_notification(
    user_id: int,
    order_id: int,
):
    create_background_notification(
        user_id=user_id,
        title="Order Created",
        message=f"Your order #{order_id} has been created successfully.",
    )


def order_confirmed_notification(
    user_id: int,
    order_id: int,
):
    create_background_notification(
        user_id=user_id,
        title="Order Confirmed",
        message=f"Your order #{order_id} has been confirmed.",
    )


def order_shipped_notification(
    user_id: int,
    order_id: int,
):
    create_background_notification(
        user_id=user_id,
        title="Order Shipped",
        message=f"Your order #{order_id} has been shipped.",
    )


def order_delivered_notification(
    user_id: int,
    order_id: int,
):
    create_background_notification(
        user_id=user_id,
        title="Order Delivered",
        message=f"Your order #{order_id} has been delivered.",
    )


def order_cancelled_notification(
    user_id: int,
    order_id: int,
):
    create_background_notification(
        user_id=user_id,
        title="Order Cancelled",
        message=f"Your order #{order_id} has been cancelled.",
    )


def payment_completed_notification(
    user_id: int,
    payment_id: int,
):
    create_background_notification(
        user_id=user_id,
        title="Payment Completed",
        message=f"Payment #{payment_id} has been completed successfully.",
    )


def low_stock_notification(
    user_id: int,
    product_name: str,
):
    create_background_notification(
        user_id=user_id,
        title="Low Stock Alert",
        message=f"Product '{product_name}' is running low on stock.",
    )