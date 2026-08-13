from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import (
    get_current_user,
    require_roles,
)
from app.models.payment import Payment
from app.schemas.payment import (
    PaymentCreate,
    PaymentResponse,
)
from app.services.payment_service import (
    create_payment_service,
    get_payment,
    refund_payment,
)

router = APIRouter(
    prefix="/payments",
    tags=["Payments"],
)


# =========================================================
# CREATE PAYMENT
# =========================================================

@router.post(
    "",
    response_model=PaymentResponse,
)
def create(
    data: PaymentCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    try:
        payment = create_payment_service(
            db=db,
            order_id=data.order_id,
            payment_method=data.payment_method,
        )

        db.commit()
        db.refresh(payment)

        return payment

    except ValueError as exc:
        db.rollback()

        raise HTTPException(
            status_code=400,
            detail=str(exc),
        )


# =========================================================
# GET ALL PAYMENTS
# Admin / Staff
# =========================================================

@router.get(
    "",
    response_model=list[PaymentResponse],
    dependencies=[
        Depends(require_roles("Admin", "Staff"))
    ],
)
def get_all_payments(
    db: Session = Depends(get_db),
):
    return (
        db.query(Payment)
        .order_by(Payment.id.desc())
        .all()
    )


# =========================================================
# GET ONE PAYMENT
# =========================================================

@router.get(
    "/{payment_id}",
    response_model=PaymentResponse,
)
def get_one(
    payment_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    try:
        return get_payment(
            db,
            payment_id,
        )

    except ValueError as exc:
        raise HTTPException(
            status_code=404,
            detail=str(exc),
        )


# =========================================================
# REFUND PAYMENT
# Admin / Staff
# =========================================================

@router.post(
    "/{payment_id}/refund",
    response_model=PaymentResponse,
    dependencies=[
        Depends(require_roles("Admin", "Staff"))
    ],
)
def refund(
    payment_id: int,
    db: Session = Depends(get_db),
):
    try:
        payment = refund_payment(
            db,
            payment_id,
        )

        db.commit()
        db.refresh(payment)

        return payment

    except ValueError as exc:
        db.rollback()

        raise HTTPException(
            status_code=400,
            detail=str(exc),
        )