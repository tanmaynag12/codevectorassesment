from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app import crud
from app.database import get_db
from app.schemas import ProductResponse, ProductsResponse

router = APIRouter()


@router.get("/products", response_model=ProductsResponse)
def list_products(
    limit: int = Query(20, ge=1, le=100),
    cursor: str | None = None,
    category: str | None = None,
    db: Session = Depends(get_db),
):
    try:
        products, next_cursor = crud.get_products(
    db,
    limit=limit,
    cursor=cursor,
    category=category,
)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid cursor")

    items = [ProductResponse.model_validate(product) for product in products]
    return ProductsResponse(items=items, next_cursor=next_cursor)