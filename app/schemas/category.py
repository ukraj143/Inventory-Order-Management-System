from typing import Optional

from pydantic import BaseModel, Field


class CategoryCreate(BaseModel):
    name: str
    description: Optional[str] = None
    status: bool = True


class CategoryUpdate(BaseModel):
    name: Optional[str] = Field(default=None)
    description: Optional[str] = None
    status: Optional[bool] = None


class CategoryResponse(BaseModel):
    id: int
    name: str
    description: Optional[str]
    status: bool

    class Config:
        orm_mode = True