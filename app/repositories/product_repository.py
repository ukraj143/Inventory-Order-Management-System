from typing import Optional
from decimal import Decimal

from sqlalchemy.orm import Session

from app.models.product import Product


def get_product_by_id(db: Session, product_id: int):
    return (
        db.query(Product)
        .filter(Product.id == product_id)
        .first()
    )


def get_product_by_sku(db: Session, sku: str):
    return (
        db.query(Product)
        .filter(Product.sku == sku)
        .first()
    )


def get_products(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    search: Optional[str] = None,
    category_id: Optional[int] = None,
    min_price: Optional[Decimal] = None,
    max_price: Optional[Decimal] = None,
    status: Optional[bool] = None,
):
    query = db.query(Product)

    if search:
        query = query.filter(
            Product.name.ilike(f"%{search}%")
        )

    if category_id is not None:
        query = query.filter(
            Product.category_id == category_id
        )

    if min_price is not None:
        query = query.filter(
            Product.price >= min_price
        )

    if max_price is not None:
        query = query.filter(
            Product.price <= max_price
        )

    if status is not None:
        query = query.filter(
            Product.status == status
        )

    return query.offset(skip).limit(limit).all()


def create_product(db: Session, product: Product):
    db.add(product)
    db.flush()
    db.refresh(product)
    return product


def update_product(db: Session, product: Product):
    db.add(product)
    db.flush()
    db.refresh(product)
    return product


def delete_product(db: Session, product: Product):
    db.delete(product)
    db.flush()
