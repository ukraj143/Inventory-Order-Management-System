from fastapi import (
    APIRouter,
    Depends,
    File,
    Form,
    HTTPException,
    UploadFile,
    status,
)
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_user

from app.models.user import User

from app.schemas.auth import (
    RegisterRequest,
    Token,
)

from app.schemas.user import (
    ChangePassword,
    UserProfileUpdate,
    UserResponse,
)

from app.services.auth_service import (
    login_user,
    register_user,
)

from app.services.user_service import (
    change_password,
    get_profile,
    update_profile,
    upload_profile_image,
)


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)


# =========================================================
# REGISTER
# =========================================================

@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
)
def register(
    data: RegisterRequest,
    db: Session = Depends(get_db),
):
    try:
        return register_user(
            db=db,
            full_name=data.full_name,
            email=data.email,
            password=data.password,
            role=data.role,
        )

    except ValueError as exc:
        raise HTTPException(
            status_code=400,
            detail=str(exc),
        )


# =========================================================
# LOGIN - OAuth2 / Swagger compatible
# =========================================================

@router.post(
    "/login",
    response_model=Token,
)
def login(
    username: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db),
):
    result = login_user(
        db=db,
        email=username,
        password=password,
    )

    if not result:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password",
        )

    return {
        "access_token": result["access_token"],
        "token_type": "bearer",
    }


# =========================================================
# GET PROFILE
# =========================================================

@router.get(
    "/profile",
    response_model=UserResponse,
)
def profile(
    current_user: User = Depends(get_current_user),
):
    return current_user


# =========================================================
# UPDATE PROFILE
# =========================================================

@router.put(
    "/profile",
    response_model=UserResponse,
)
def update_user_profile(
    data: UserProfileUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        return update_profile(
            db,
            current_user.id,
            data.full_name,
        )

    except ValueError as exc:
        raise HTTPException(
            status_code=404,
            detail=str(exc),
        )


# =========================================================
# CHANGE PASSWORD
# =========================================================

@router.put("/change-password")
def update_password(
    data: ChangePassword,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        change_password(
            db=db,
            user_id=current_user.id,
            current_password=data.current_password,
            new_password=data.new_password,
        )

        db.commit()

        return {
            "message": "Password changed successfully"
        }

    except ValueError as exc:
        db.rollback()

        raise HTTPException(
            status_code=400,
            detail=str(exc),
        )


# =========================================================
# PROFILE IMAGE UPLOAD
# =========================================================

@router.post(
    "/profile/image",
    response_model=UserResponse,
)
async def upload_profile_image_route(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        return await upload_profile_image(
            db=db,
            user=current_user,
            file=file,
        )

    except ValueError as exc:
        db.rollback()

        raise HTTPException(
            status_code=400,
            detail=str(exc),
        )