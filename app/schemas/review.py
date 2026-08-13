from typing import Optional

from pydantic import BaseModel, Field


class ReviewCreate(BaseModel):
    product_id: int
    order_id: int
    rating: int = Field(ge=1, le=5)
    review: str


class ReviewUpdate(BaseModel):
    rating: Optional[int] = Field(
        default=None,
        ge=1,
        le=5,
    )
    review: Optional[str] = None


class ReviewResponse(BaseModel):
    id: int
    product_id: int
    customer_id: int
    order_id: int
    rating: int
    review: str

    class Config:
        orm_mode = True