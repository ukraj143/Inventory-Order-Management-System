from typing import Optional
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import (
    get_current_user,
    require_roles,
)
from app.schemas.category import (
    CategoryCreate,
    CategoryResponse,
    CategoryUpdate,
)
from app.services.category_service import (
    create_category_service,
    get_category,
    list_categories,
    remove_category,
    update_category,
)

router = APIRouter(
    prefix="/categories",
    tags=["Categories"],
)


@router.post(
    "",
    response_model=CategoryResponse,
    dependencies=[
        Depends(require_roles("Admin"))
    ],
)
def create(
    data: CategoryCreate,
    db: Session = Depends(get_db),
):
    try:
        category = create_category_service(
            db,
            data.name,
            data.description,
            data.status,
        )
        db.commit()
        return category

    except ValueError as exc:
        db.rollback()
        raise HTTPException(400, str(exc))


@router.get(
    "",
    response_model=list[CategoryResponse],
)
def get_all(
    skip: int = 0,
    limit: int = 100,
    search: Optional[str] = None,
    db: Session = Depends(get_db),
):
    return list_categories(
        db,
        skip,
        limit,
        search,
    )


@router.get(
    "/{category_id}",
    response_model=CategoryResponse,
)
def get_one(
    category_id: int,
    db: Session = Depends(get_db),
):
    try:
        return get_category(db, category_id)
    except ValueError as exc:
        raise HTTPException(404, str(exc))


@router.put(
    "/{category_id}",
    response_model=CategoryResponse,
    dependencies=[
        Depends(require_roles("Admin"))
    ],
)
def update(
    category_id: int,
    data: CategoryUpdate,
    db: Session = Depends(get_db),
):
    try:
        category = update_category(
            db=db,
            category_id=category_id,
            name=data.name,
            description=data.description,
            status=data.status,
        )

        db.commit()
        return category

    except ValueError as exc:
        db.rollback()
        raise HTTPException(400, str(exc))


@router.delete(
    "/{category_id}",
    dependencies=[
        Depends(require_roles("Admin"))
    ],
)
def delete(
    category_id: int,
    db: Session = Depends(get_db),
):
    try:
        remove_category(
            db,
            category_id,
        )

        db.commit()

        return {
            "message": "Category deleted successfully"
        }

    except ValueError as exc:
        db.rollback()
        raise HTTPException(400, str(exc))
