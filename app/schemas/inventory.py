from typing import Optional

from pydantic import BaseModel, Field


class InventoryCreate(BaseModel):
    product_id: int
    current_stock: int = Field(default=0, ge=0)
    minimum_stock_level: int = Field(default=0, ge=0)
    maximum_stock_level: int = Field(default=0, ge=0)


class InventoryUpdate(BaseModel):
    current_stock: Optional[int] = Field(default=None, ge=0)
    minimum_stock_level: Optional[int] = Field(default=None, ge=0)
    maximum_stock_level: Optional[int] = Field(default=None, ge=0)


class StockUpdate(BaseModel):
    quantity: int = Field(gt=0)


class InventoryResponse(BaseModel):
    id: int
    product_id: int
    current_stock: int
    minimum_stock_level: int
    maximum_stock_level: int

    class Config:
        orm_mode = True