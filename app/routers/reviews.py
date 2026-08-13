from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import require_roles
from app.schemas.review import (
    ReviewCreate,
    ReviewResponse,
    ReviewUpdate,
)
from app.services.review_service import (
    create_review_service,
    delete_review_service,
    get_reviews_for_product,
    update_review_service,
)

router = APIRouter(
    prefix="/reviews",
    tags=["Reviews"],
)


@router.post(
    "",
    response_model=ReviewResponse,
)
def create(
    data: ReviewCreate,
    db: Session = Depends(get_db),
    current_user=Depends(
        require_roles("Customer")
    ),
):
    try:
        review = create_review_service(
            db=db,
            customer_id=current_user.id,
            product_id=data.product_id,
            order_id=data.order_id,
            rating=data.rating,
            review_text=data.review,
        )

        db.commit()
        return review

    except ValueError as exc:
        db.rollback()
        raise HTTPException(400, str(exc))


@router.get(
    "/product/{product_id}",
    response_model=list[ReviewResponse],
)
def get_product_reviews(
    product_id: int,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
):
    return get_reviews_for_product(
        db,
        product_id,
        skip,
        limit,
    )


@router.put(
    "/{review_id}",
    response_model=ReviewResponse,
)
def update(
    review_id: int,
    data: ReviewUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(
        require_roles("Customer")
    ),
):
    try:
        review = update_review_service(
            db=db,
            review_id=review_id,
            customer_id=current_user.id,
            rating=data.rating,
            review_text=data.review,
        )

        db.commit()
        return review

    except ValueError as exc:
        db.rollback()
        raise HTTPException(400, str(exc))


@router.delete(
    "/{review_id}",
)
def delete(
    review_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(
        require_roles("Customer")
    ),
):
    try:
        delete_review_service(
            db,
            review_id,
            current_user.id,
        )

        db.commit()

        return {
            "message": "Review deleted successfully"
        }

    except ValueError as exc:
        db.rollback()
        raise HTTPException(400, str(exc))