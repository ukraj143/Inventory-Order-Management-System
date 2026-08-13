from sqlalchemy.orm import Session

from app.models.notification import Notification
from app.repositories.notification_repository import (
    create_notification,
    get_notification_by_id,
    get_user_notifications,
    update_notification,
)


def create_notification_service(
    db: Session,
    user_id: int,
    title: str,
    message: str,
):
    notification = Notification(
        user_id=user_id,
        title=title,
        message=message,
    )

    return create_notification(
        db,
        notification,
    )


def get_notifications(
    db: Session,
    user_id: int,
    skip: int = 0,
    limit: int = 100,
):
    return get_user_notifications(
        db,
        user_id,
        skip,
        limit,
    )


def mark_notification_as_read(
    db: Session,
    notification_id: int,
    user_id: int,
):
    notification = get_notification_by_id(
        db,
        notification_id,
    )

    if not notification:
        raise ValueError(
            "Notification not found"
        )

    if notification.user_id != user_id:
        raise ValueError(
            "You can only update your own notifications"
        )

    notification.is_read = True

    db.flush()
    db.refresh(notification)

    return notification