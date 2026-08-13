from decimal import Decimal
from typing import Optional

from pydantic import BaseModel, Field


class ProductCreate(BaseModel):
    name: str
    description: Optional[str] = None
    category_id: int
    price: Decimal = Field(gt=0)
    sku: str
    stock_quantity: int = Field(default=0, ge=0)
    status: bool = True


class ProductUpdate(BaseModel):
    name: Optional[str] = Field(default=None)
    description: Optional[str] = None
    category_id: Optional[int] = None
    price: Optional[Decimal] = Field(default=None, gt=0)
    sku: Optional[str] = Field(default=None)
    status: Optional[bool] = None


class ProductResponse(BaseModel):
    id: int
    name: str
    description: Optional[str]
    category_id: int
    price: Decimal
    sku: str
    stock_quantity: int
    status: bool
    image: Optional[str]

    class Config:
        orm_mode = True