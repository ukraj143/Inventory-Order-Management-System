from datetime import datetime
from typing import Optional

from pydantic import BaseModel, EmailStr, Field


class UserResponse(BaseModel):
    id: int
    full_name: str
    email: EmailStr
    role: str
    profile_image: Optional[str] = None
    is_active: bool
    created_at: datetime

    class Config:
        orm_mode = True


class UserProfileUpdate(BaseModel):
    full_name: Optional[str] = Field(
        default=None,
        min_length=2,
        max_length=100,
    )


class ChangePassword(BaseModel):
    current_password: str = Field(
        min_length=6,
    )

    new_password: str = Field(
        min_length=6,
    )