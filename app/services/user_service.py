from typing import Optional

from fastapi import UploadFile
from sqlalchemy.orm import Session

from app.models.user import User
from app.utils.file_upload import save_upload_file
from app.repositories.user_repository import UserRepository
from app.core.security import hash_password, verify_password


class UserService:

    def __init__(self, db: Session):
        self.repository = UserRepository(db)

    def get_user_by_id(self, user_id: int):
        return self.repository.get_by_id(user_id)

    def get_user_by_email(self, email: str):
        return self.repository.get_by_email(email)

    def create_user(
        self,
        full_name: str,
        email: str,
        password: str,
        role: str = "Customer",
    ):
        hashed_password = hash_password(password)

        user = User(
            full_name=full_name,
            email=email,
            hashed_password=hashed_password,
            role=role,
        )

        return self.repository.create(user)

    def update_profile(
        self,
        user: User,
        full_name: Optional[str] = None,
    ):
        if full_name is not None:
            user.full_name = full_name

        return self.repository.update(user)

    def change_password(
        self,
        user: User,
        current_password: str,
        new_password: str,
    ):
        if not verify_password(
            current_password,
            user.hashed_password,
        ):
            raise ValueError(
                "Current password is incorrect"
            )

        user.hashed_password = hash_password(
            new_password
        )

        return self.repository.update(user)


# =========================================================
# COMPATIBILITY FUNCTIONS
# =========================================================

def change_password(
    db: Session,
    user: User,
    current_password: str,
    new_password: str,
):
    if not verify_password(
        current_password,
        user.hashed_password,
    ):
        raise ValueError(
            "Current password is incorrect"
        )

    user.hashed_password = hash_password(
        new_password
    )

    db.commit()
    db.refresh(user)

    return user


def update_profile(
    db: Session,
    user: User,
    full_name: Optional[str] = None,
):
    if full_name is not None:
        user.full_name = full_name

    db.commit()
    db.refresh(user)

    return user


def get_profile(user: User) -> User:
    return user


# =========================================================
# PROFILE IMAGE UPLOAD
# =========================================================

async def upload_profile_image(
    db: Session,
    user: User,
    file: UploadFile,
):
    filename = await save_upload_file(
        file,
        "profiles",
    )

    user.profile_image = filename

    db.commit()
    db.refresh(user)

    return user