from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import (
    require_roles,
)
from app.schemas.dashboard import (
    AdminDashboardResponse,
    CustomerDashboardResponse,
    StaffDashboardResponse,
)
from app.services.dashboard_service import (
    get_admin_dashboard,
    get_customer_dashboard,
    get_staff_dashboard,
)

router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"],
)


@router.get(
    "/admin",
    response_model=AdminDashboardResponse,
    dependencies=[
        Depends(require_roles("Admin"))
    ],
)
def admin_dashboard(
    db: Session = Depends(get_db),
):
    return get_admin_dashboard(db)


@router.get(
    "/staff",
    response_model=StaffDashboardResponse,
    dependencies=[
        Depends(require_roles("Admin", "Staff"))
    ],
)
def staff_dashboard(
    db: Session = Depends(get_db),
):
    return get_staff_dashboard(db)


@router.get(
    "/customer",
    response_model=CustomerDashboardResponse,
)
def customer_dashboard(
    db: Session = Depends(get_db),
    current_user=Depends(
        require_roles("Customer")
    ),
):
    return get_customer_dashboard(
        db,
        current_user.id,
    )