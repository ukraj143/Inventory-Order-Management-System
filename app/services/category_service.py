from typing import Optional
from sqlalchemy.orm import Session

from app.models.category import Category
from app.repositories.category_repository import (
    create_category,
    delete_category,
    get_categories,
    get_category_by_id,
    get_category_by_name,
)


def create_category_service(
    db: Session,
    name: str,
    description: Optional[str],
    status: bool,
):
    if get_category_by_name(db, name):
        raise ValueError("Category already exists")

    category = Category(
        name=name,
        description=description,
        status=status,
    )

    return create_category(db, category)


def list_categories(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    search: Optional[str] = None,
):
    return get_categories(
        db,
        skip,
        limit,
        search,
    )


def get_category(db: Session, category_id: int):
    category = get_category_by_id(db, category_id)

    if not category:
        raise ValueError("Category not found")

    return category


def update_category(
    db: Session,
    category_id: int,
    name: Optional[str] = None,
    description: Optional[str] = None,
    status: Optional[bool] = None,
):
    category = get_category(db, category_id)

    if name is not None and name != category.name:
        if get_category_by_name(db, name):
            raise ValueError("Category already exists")
        category.name = name

    if description is not None:
        category.description = description

    if status is not None:
        category.status = status

    db.flush()
    db.refresh(category)

    return category


def remove_category(
    db: Session,
    category_id: int,
):
    category = get_category(db, category_id)

    if category.products:
        raise ValueError(
            "Cannot delete category with products"
        )

    delete_category(db, category)

    return True
