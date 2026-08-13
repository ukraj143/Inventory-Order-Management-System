from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import require_roles
from app.schemas.inventory import (
    InventoryCreate,
    InventoryResponse,
    InventoryUpdate,
    StockUpdate,
)
from app.services.inventory_service import (
    add_stock,
    create_inventory_service,
    get_low_stock_products,
    get_product_inventory,
    list_inventory,
    remove_stock,
    update_inventory_service,
)

router = APIRouter(
    prefix="/inventory",
    tags=["Inventory"],
)


@router.post(
    "",
    response_model=InventoryResponse,
    dependencies=[
        Depends(require_roles("Admin", "Staff"))
    ],
)
def create(
    data: InventoryCreate,
    db: Session = Depends(get_db),
):
    try:
        inventory = create_inventory_service(
            db=db,
            product_id=data.product_id,
            current_stock=data.current_stock,
            minimum_stock_level=data.minimum_stock_level,
            maximum_stock_level=data.maximum_stock_level,
        )

        db.commit()
        return inventory

    except ValueError as exc:
        db.rollback()
        raise HTTPException(400, str(exc))


@router.get(
    "",
    response_model=list[InventoryResponse],
    dependencies=[
        Depends(require_roles("Admin", "Staff"))
    ],
)
def get_all(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
):
    return list_inventory(
        db,
        skip,
        limit,
    )


@router.get(
    "/low-stock",
    response_model=list[InventoryResponse],
    dependencies=[
        Depends(require_roles("Admin", "Staff"))
    ],
)
def low_stock(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
):
    return get_low_stock_products(
        db,
        skip,
        limit,
    )


@router.get(
    "/{product_id}",
    response_model=InventoryResponse,
    dependencies=[
        Depends(require_roles("Admin", "Staff"))
    ],
)
def get_one(
    product_id: int,
    db: Session = Depends(get_db),
):
    try:
        return get_product_inventory(
            db,
            product_id,
        )
    except ValueError as exc:
        raise HTTPException(404, str(exc))


@router.put(
    "/{product_id}",
    response_model=InventoryResponse,
    dependencies=[
        Depends(require_roles("Admin", "Staff"))
    ],
)
def update(
    product_id: int,
    data: InventoryUpdate,
    db: Session = Depends(get_db),
):
    try:
        inventory = update_inventory_service(
            db=db,
            product_id=product_id,
            current_stock=data.current_stock,
            minimum_stock_level=data.minimum_stock_level,
            maximum_stock_level=data.maximum_stock_level,
        )

        db.commit()
        return inventory

    except ValueError as exc:
        db.rollback()
        raise HTTPException(400, str(exc))


@router.post(
    "/{product_id}/add-stock",
    response_model=InventoryResponse,
    dependencies=[
        Depends(require_roles("Admin", "Staff"))
    ],
)
def add(
    product_id: int,
    data: StockUpdate,
    db: Session = Depends(get_db),
):
    try:
        inventory = add_stock(
            db,
            product_id,
            data.quantity,
        )

        db.commit()
        return inventory

    except ValueError as exc:
        db.rollback()
        raise HTTPException(400, str(exc))


@router.post(
    "/{product_id}/remove-stock",
    response_model=InventoryResponse,
    dependencies=[
        Depends(require_roles("Admin", "Staff"))
    ],
)
def remove(
    product_id: int,
    data: StockUpdate,
    db: Session = Depends(get_db),
):
    try:
        inventory = remove_stock(
            db,
            product_id,
            data.quantity,
        )

        db.commit()
        return inventory

    except ValueError as exc:
        db.rollback()
        raise HTTPException(400, str(exc))