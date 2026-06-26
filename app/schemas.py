from datetime import datetime

from pydantic import BaseModel, ConfigDict


class ProductResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    category: str
    price: float
    created_at: datetime
    updated_at: datetime


class ProductsResponse(BaseModel):
    items: list[ProductResponse]
    next_cursor: str | None