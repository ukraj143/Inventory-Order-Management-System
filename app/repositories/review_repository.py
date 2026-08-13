from sqlalchemy.orm import Session

from app.models.review import Review


def get_review_by_id(db: Session, review_id: int):
    return (
        db.query(Review)
        .filter(Review.id == review_id)
        .first()
    )


def get_product_reviews(
    db: Session,
    product_id: int,
    skip: int = 0,
    limit: int = 100
):
    return (
        db.query(Review)
        .filter(Review.product_id == product_id)
        .order_by(Review.created_at.desc())
        .offset(skip)
        .limit(limit)
        .all()
    )


def get_review_by_product_customer_order(
    db: Session,
    product_id: int,
    customer_id: int,
    order_id: int
):
    return (
        db.query(Review)
        .filter(
            Review.product_id == product_id,
            Review.customer_id == customer_id,
            Review.order_id == order_id
        )
        .first()
    )


def create_review(db: Session, review: Review):
    db.add(review)
    db.flush()
    db.refresh(review)
    return review


def update_review(db: Session, review: Review):
    db.add(review)
    db.flush()
    db.refresh(review)
    return review


def delete_review(db: Session, review: Review):
    db.delete(review)
    db.flush()