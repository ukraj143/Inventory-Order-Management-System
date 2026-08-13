from typing import Optional

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import (
    get_current_user,
    require_roles,
)
from app.schemas.order import (
    OrderCreate,
    OrderResponse,
    OrderStatusResponse,
)
from app.services.order_service import (
    cancel_customer_order,
    change_order_status,
    create_order_service,
    get_customer_order_history,
    get_order,
    get_orders,
)

router = APIRouter(
    prefix="/orders",
    tags=["Orders"],
)


# =========================================================
# CREATE ORDER
# =========================================================

@router.post(
    "",
    response_model=OrderResponse,
)
def create(
    data: OrderCreate,
    db: Session = Depends(get_db),
    current_user=Depends(
        require_roles("Customer")
    ),
):
    try:
        order = create_order_service(
            db=db,
            customer_id=current_user.id,
            items=data.items,
        )

        db.commit()
        db.refresh(order)

        return order

    except ValueError as exc:
        db.rollback()
        raise HTTPException(
            status_code=400,
            detail=str(exc),
        )


# =========================================================
# GET ALL ORDERS
# Customer -> Own orders
# Admin/Staff -> All orders
# =========================================================

@router.get(
    "",
    response_model=list[OrderResponse],
)
def get_all(
    skip: int = 0,
    limit: int = 100,
    status: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    if current_user.role == "Customer":
        return get_customer_order_history(
            db,
            current_user.id,
            skip,
            limit,
        )

    return get_orders(
        db,
        skip,
        limit,
        status,
    )


# =========================================================
# GET MY ORDERS
# Customer only
# =========================================================

@router.get(
    "/my-orders",
    response_model=list[OrderResponse],
)
def get_my_orders(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user=Depends(
        require_roles("Customer")
    ),
):
    return get_customer_order_history(
        db,
        current_user.id,
        skip,
        limit,
    )


# =========================================================
# GET ONE ORDER
# =========================================================

@router.get(
    "/{order_id}",
    response_model=OrderResponse,
)
def get_one(
    order_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    try:
        order = get_order(
            db,
            order_id,
        )

        # Customer can only see their own order
        if (
            current_user.role == "Customer"
            and order.customer_id != current_user.id
        ):
            raise HTTPException(
                status_code=403,
                detail="You can only view your own orders",
            )

        return order

    except ValueError as exc:
        raise HTTPException(
            status_code=404,
            detail=str(exc),
        )


# =========================================================
# CONFIRM ORDER
# Admin / Staff
# =========================================================

@router.put(
    "/{order_id}/confirm",
    response_model=OrderStatusResponse,
)
def confirm(
    order_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(
        require_roles("Admin", "Staff")
    ),
):
    return update_status(
        db,
        order_id,
        "Confirmed",
    )


# =========================================================
# SHIP ORDER
# Admin / Staff
# =========================================================

@router.put(
    "/{order_id}/ship",
    response_model=OrderStatusResponse,
)
def ship(
    order_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(
        require_roles("Admin", "Staff")
    ),
):
    return update_status(
        db,
        order_id,
        "Shipped",
    )


# =========================================================
# DELIVER ORDER
# Admin / Staff
# =========================================================

@router.put(
    "/{order_id}/deliver",
    response_model=OrderStatusResponse,
)
def deliver(
    order_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(
        require_roles("Admin", "Staff")
    ),
):
    return update_status(
        db,
        order_id,
        "Delivered",
    )


# =========================================================
# CANCEL ORDER
# Customer / Admin / Staff
# =========================================================

@router.put(
    "/{order_id}/cancel",
    response_model=OrderStatusResponse,
)
def cancel(
    order_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    try:

        # Customer can cancel only their own order
        if current_user.role == "Customer":

            order = cancel_customer_order(
                db,
                order_id,
                current_user.id,
            )

        # Admin / Staff can cancel any order
        else:

            order = change_order_status(
                db,
                order_id,
                "Cancelled",
            )

        db.commit()

        return {
            "id": order.id,
            "status": order.status,
        }

    except ValueError as exc:
        db.rollback()

        raise HTTPException(
            status_code=400,
            detail=str(exc),
        )


# =========================================================
# COMMON ORDER STATUS UPDATE
# =========================================================

def update_status(
    db: Session,
    order_id: int,
    new_status: str,
):
    try:

        order = change_order_status(
            db,
            order_id,
            new_status,
        )

        db.commit()

        return {
            "id": order.id,
            "status": order.status,
        }

    except ValueError as exc:
        db.rollback()

        raise HTTPException(
            status_code=400,
            detail=str(exc),
        )