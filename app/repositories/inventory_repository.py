from sqlalchemy.orm import Session

from app.models.inventory import Inventory


def get_inventory_by_id(db: Session, inventory_id: int):
    return (
        db.query(Inventory)
        .filter(Inventory.id == inventory_id)
        .first()
    )


def get_inventory_by_product_id(
    db: Session,
    product_id: int
):
    return (
        db.query(Inventory)
        .filter(Inventory.product_id == product_id)
        .first()
    )


def get_inventory(
    db: Session,
    skip: int = 0,
    limit: int = 100
):
    return (
        db.query(Inventory)
        .offset(skip)
        .limit(limit)
        .all()
    )


def get_low_stock_inventory(
    db: Session,
    skip: int = 0,
    limit: int = 100
):
    return (
        db.query(Inventory)
        .filter(
            Inventory.current_stock
            <= Inventory.minimum_stock_level
        )
        .offset(skip)
        .limit(limit)
        .all()
    )


def create_inventory(db: Session, inventory: Inventory):
    db.add(inventory)
    db.flush()
    db.refresh(inventory)
    return inventory


def update_inventory(db: Session, inventory: Inventory):
    db.add(inventory)
    db.flush()
    db.refresh(inventory)
    return inventory