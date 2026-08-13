from typing import Optional
from datetime import datetime

from sqlalchemy.orm import Session

from app.models.inventory import Inventory
from app.repositories.inventory_repository import (
    create_inventory,
    get_inventory,
    get_inventory_by_product_id,
    get_low_stock_inventory,
    update_inventory,
)
from app.repositories.product_repository import get_product_by_id


def create_inventory_service(
    db: Session,
    product_id: int,
    current_stock: int,
    minimum_stock_level: int,
    maximum_stock_level: int,
):
    product = get_product_by_id(db, product_id)

    if not product:
        raise ValueError("Product not found")

    if get_inventory_by_product_id(db, product_id):
        raise ValueError("Inventory already exists")

    if (
        maximum_stock_level > 0
        and current_stock > maximum_stock_level
    ):
        raise ValueError(
            "Current stock cannot exceed maximum stock"
        )

    inventory = Inventory(
        product_id=product_id,
        current_stock=current_stock,
        minimum_stock_level=minimum_stock_level,
        maximum_stock_level=maximum_stock_level,
    )

    product.stock_quantity = current_stock

    return create_inventory(db, inventory)


def list_inventory(
    db: Session,
    skip: int = 0,
    limit: int = 100,
):
    return get_inventory(db, skip, limit)


def get_product_inventory(
    db: Session,
    product_id: int,
):
    inventory = get_inventory_by_product_id(
        db,
        product_id,
    )

    if not inventory:
        raise ValueError("Inventory not found")

    return inventory


def update_inventory_service(
    db: Session,
    product_id: int,
    current_stock: Optional[int] = None,
    minimum_stock_level: Optional[int] = None,
    maximum_stock_level: Optional[int] = None,
):
    inventory = get_product_inventory(db, product_id)
    product = get_product_by_id(db, product_id)

    if maximum_stock_level is not None:
        if (
            maximum_stock_level > 0
            and inventory.current_stock > maximum_stock_level
        ):
            raise ValueError(
                "Current stock cannot exceed maximum stock"
            )
        inventory.maximum_stock_level = maximum_stock_level

    if minimum_stock_level is not None:
        inventory.minimum_stock_level = minimum_stock_level

    if current_stock is not None:
        if (
            inventory.maximum_stock_level > 0
            and current_stock > inventory.maximum_stock_level
        ):
            raise ValueError(
                "Stock exceeds maximum stock level"
            )

        inventory.current_stock = current_stock
        product.stock_quantity = current_stock

    inventory.last_updated = datetime.utcnow()

    db.flush()
    db.refresh(inventory)

    return inventory


def add_stock(
    db: Session,
    product_id: int,
    quantity: int,
):
    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero")

    inventory = get_product_inventory(db, product_id)
    product = get_product_by_id(db, product_id)

    new_stock = inventory.current_stock + quantity

    if (
        inventory.maximum_stock_level > 0
        and new_stock > inventory.maximum_stock_level
    ):
        raise ValueError(
            "Stock exceeds maximum stock level"
        )

    inventory.current_stock = new_stock
    product.stock_quantity = new_stock
    inventory.last_updated = datetime.utcnow()

    db.flush()
    db.refresh(inventory)

    return inventory


def remove_stock(
    db: Session,
    product_id: int,
    quantity: int,
):
    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero")

    inventory = get_product_inventory(db, product_id)
    product = get_product_by_id(db, product_id)

    if quantity > inventory.current_stock:
        raise ValueError("Insufficient stock")

    new_stock = inventory.current_stock - quantity

    if new_stock < 0:
        raise ValueError("Stock cannot become negative")

    inventory.current_stock = new_stock
    product.stock_quantity = new_stock
    inventory.last_updated = datetime.utcnow()

    db.flush()
    db.refresh(inventory)

    return inventory


def get_low_stock_products(
    db: Session,
    skip: int = 0,
    limit: int = 100,
):
    return get_low_stock_inventory(
        db,
        skip,
        limit,
    )
