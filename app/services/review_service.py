from typing import Optional
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.review import Review
from app.repositories.order_repository import get_order_by_id
from app.repositories.product_repository import get_product_by_id
from app.repositories.review_repository import (
    create_review,
    delete_review,
    get_product_reviews,
    get_review_by_id,
    get_review_by_product_customer_order,
    update_review,
)


def create_review_service(
    db: Session,
    customer_id: int,
    product_id: int,
    order_id: int,
    rating: int,
    review_text: str,
):
    product = get_product_by_id(
        db,
        product_id,
    )

    if not product:
        raise ValueError("Product not found")

    order = get_order_by_id(
        db,
        order_id,
    )

    if not order:
        raise ValueError("Order not found")

    if order.customer_id != customer_id:
        raise ValueError(
            "You can only review your own orders"
        )

    if order.status != "Delivered":
        raise ValueError(
            "Only completed orders can be reviewed"
        )

    purchased = any(
        item.product_id == product_id
        for item in order.items
    )

    if not purchased:
        raise ValueError(
            "You did not purchase this product"
        )

    existing = get_review_by_product_customer_order(
        db,
        product_id,
        customer_id,
        order_id,
    )

    if existing:
        raise ValueError(
            "You already reviewed this product for this order"
        )

    new_review = Review(
        product_id=product_id,
        customer_id=customer_id,
        order_id=order_id,
        rating=rating,
        review=review_text,
    )

    return create_review(db, new_review)


def get_reviews_for_product(
    db: Session,
    product_id: int,
    skip: int = 0,
    limit: int = 100,
):
    return get_product_reviews(
        db,
        product_id,
        skip,
        limit,
    )


def get_review(
    db: Session,
    review_id: int,
):
    review = get_review_by_id(
        db,
        review_id,
    )

    if not review:
        raise ValueError("Review not found")

    return review


def update_review_service(
    db: Session,
    review_id: int,
    customer_id: int,
    rating: Optional[int] = None,
    review_text: Optional[str] = None,
):
    review = get_review(
        db,
        review_id,
    )

    if review.customer_id != customer_id:
        raise ValueError(
            "You can only update your own review"
        )

    if rating is not None:
        review.rating = rating

    if review_text is not None:
        review.review = review_text

    db.flush()
    db.refresh(review)

    return review


def delete_review_service(
    db: Session,
    review_id: int,
    customer_id: int,
):
    review = get_review(
        db,
        review_id,
    )

    if review.customer_id != customer_id:
        raise ValueError(
            "You can only delete your own review"
        )

    delete_review(db, review)

    return True


def get_average_rating(
    db: Session,
    product_id: int,
):
    average = (
        db.query(func.avg(Review.rating))
        .filter(Review.product_id == product_id)
        .scalar()
    )

    return float(average) if average is not None else 0.0
