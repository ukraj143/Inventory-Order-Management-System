from typing import Optional
from sqlalchemy.orm import Session

from app.models.product import Product
from app.repositories.category_repository import get_category_by_id
from app.repositories.product_repository import (
    create_product,
    delete_product,
    get_product_by_id,
    get_product_by_sku,
    get_products,
)


def create_product_service(
    db: Session,
    name: str,
    description: Optional[str],
    category_id: int,
    price,
    sku: str,
    stock_quantity: int,
    status: bool,
):
    category = get_category_by_id(db, category_id)

    if not category:
        raise ValueError("Category not found")

    if not category.status:
        raise ValueError("Category is inactive")

    if get_product_by_sku(db, sku):
        raise ValueError("SKU already exists")

    product = Product(
        name=name,
        description=description,
        category_id=category_id,
        price=price,
        sku=sku,
        stock_quantity=stock_quantity,
        status=status,
    )

    return create_product(db, product)


def list_products(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    search: Optional[str] = None,
    category_id: Optional[int] = None,
    min_price=None,
    max_price=None,
    status: Optional[bool] = None,
):
    return get_products(
        db=db,
        skip=skip,
        limit=limit,
        search=search,
        category_id=category_id,
        min_price=min_price,
        max_price=max_price,
        status=status,
    )


def get_product(db: Session, product_id: int):
    product = get_product_by_id(db, product_id)

    if not product:
        raise ValueError("Product not found")

    return product


def update_product(
    db: Session,
    product_id: int,
    name: Optional[str] = None,
    description: Optional[str] = None,
    category_id: Optional[int] = None,
    price=None,
    sku: Optional[str] = None,
    status: Optional[bool] = None,
):
    product = get_product(db, product_id)

    if category_id is not None:
        category = get_category_by_id(db, category_id)

        if not category:
            raise ValueError("Category not found")

        product.category_id = category_id

    if sku is not None and sku != product.sku:
        if get_product_by_sku(db, sku):
            raise ValueError("SKU already exists")
        product.sku = sku

    if name is not None:
        product.name = name

    if description is not None:
        product.description = description

    if price is not None:
        product.price = price

    if status is not None:
        product.status = status

    db.flush()
    db.refresh(product)

    return product


def remove_product(
    db: Session,
    product_id: int,
):
    product = get_product(db, product_id)

    delete_product(db, product)

    return True
