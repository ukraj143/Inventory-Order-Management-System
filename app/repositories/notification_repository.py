from sqlalchemy.orm import Session

from app.models.notification import Notification


def get_notification_by_id(
    db: Session,
    notification_id: int
):
    return (
        db.query(Notification)
        .filter(Notification.id == notification_id)
        .first()
    )


def get_user_notifications(
    db: Session,
    user_id: int,
    skip: int = 0,
    limit: int = 100
):
    return (
        db.query(Notification)
        .filter(Notification.user_id == user_id)
        .order_by(Notification.created_at.desc())
        .offset(skip)
        .limit(limit)
        .all()
    )


def create_notification(
    db: Session,
    notification: Notification
):
    db.add(notification)
    db.flush()
    db.refresh(notification)
    return notification


def update_notification(
    db: Session,
    notification: Notification
):
    db.add(notification)
    db.flush()
    db.refresh(notification)
    return notification