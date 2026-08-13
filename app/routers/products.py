from typing import Optional
from decimal import Decimal

from fastapi import (
    APIRouter,
    Depends,
    File,
    HTTPException,
    UploadFile,
)
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import require_roles
from app.schemas.product import (
    ProductCreate,
    ProductResponse,
    ProductUpdate,
)
from app.services.product_service import (
    create_product_service,
    get_product,
    list_products,
    remove_product,
    update_product,
)
from app.utils.file_upload import save_upload_file


router = APIRouter(
    prefix="/products",
    tags=["Products"],
)


@router.post(
    "",
    response_model=ProductResponse,
    dependencies=[
        Depends(require_roles("Admin", "Staff"))
    ],
)
def create(
    data: ProductCreate,
    db: Session = Depends(get_db),
):
    try:
        product = create_product_service(
            db=db,
            name=data.name,
            description=data.description,
            category_id=data.category_id,
            price=data.price,
            sku=data.sku,
            stock_quantity=data.stock_quantity,
            status=data.status,
        )

        db.commit()

        return product

    except ValueError as exc:
        db.rollback()
        raise HTTPException(
            status_code=400,
            detail=str(exc),
        )


@router.get(
    "",
    response_model=list[ProductResponse],
)
def get_all(
    skip: int = 0,
    limit: int = 100,
    search: Optional[str] = None,
    category_id: Optional[int] = None,
    min_price: Optional[Decimal] = None,
    max_price: Optional[Decimal] = None,
    status: Optional[bool] = None,
    db: Session = Depends(get_db),
):
    return list_products(
        db=db,
        skip=skip,
        limit=limit,
        search=search,
        category_id=category_id,
        min_price=min_price,
        max_price=max_price,
        status=status,
    )


@router.get(
    "/{product_id}",
    response_model=ProductResponse,
)
def get_one(
    product_id: int,
    db: Session = Depends(get_db),
):
    try:
        return get_product(
            db,
            product_id,
        )

    except ValueError as exc:
        raise HTTPException(
            status_code=404,
            detail=str(exc),
        )


@router.put(
    "/{product_id}",
    response_model=ProductResponse,
    dependencies=[
        Depends(require_roles("Admin", "Staff"))
    ],
)
def update(
    product_id: int,
    data: ProductUpdate,
    db: Session = Depends(get_db),
):
    try:
        product = update_product(
            db=db,
            product_id=product_id,
            name=data.name,
            description=data.description,
            category_id=data.category_id,
            price=data.price,
            sku=data.sku,
            status=data.status,
        )

        db.commit()

        return product

    except ValueError as exc:
        db.rollback()

        raise HTTPException(
            status_code=400,
            detail=str(exc),
        )


@router.delete(
    "/{product_id}",
    dependencies=[
        Depends(require_roles("Admin", "Staff"))
    ],
)
def delete(
    product_id: int,
    db: Session = Depends(get_db),
):
    try:
        remove_product(
            db,
            product_id,
        )

        db.commit()

        return {
            "message": "Product deleted successfully"
        }

    except ValueError as exc:
        db.rollback()

        raise HTTPException(
            status_code=400,
            detail=str(exc),
        )


@router.post(
    "/{product_id}/image",
    response_model=ProductResponse,
    dependencies=[
        Depends(require_roles("Admin", "Staff"))
    ],
)
async def upload_image(
    product_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    try:
        product = get_product(
            db,
            product_id,
        )

        filename = await save_upload_file(
            file,
            "products",
        )

        product.image = filename

        db.commit()
        db.refresh(product)

        return product

    except ValueError as exc:
        db.rollback()

        raise HTTPException(
            status_code=400,
            detail=str(exc),
        )