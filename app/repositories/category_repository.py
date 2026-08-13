from typing import Optional
from sqlalchemy.orm import Session

from app.models.category import Category


def get_category_by_id(db: Session, category_id: int):
    return (
        db.query(Category)
        .filter(Category.id == category_id)
        .first()
    )


def get_category_by_name(db: Session, name: str):
    return (
        db.query(Category)
        .filter(Category.name.ilike(name))
        .first()
    )


def get_categories(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    search: Optional[str] = None
):
    query = db.query(Category)

    if search:
        query = query.filter(
            Category.name.ilike(f"%{search}%")
        )

    return query.offset(skip).limit(limit).all()


def create_category(db: Session, category: Category):
    db.add(category)
    db.flush()
    db.refresh(category)
    return category


def delete_category(db: Session, category: Category):
    db.delete(category)
    db.flush()
