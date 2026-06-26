import base64
from datetime import datetime

from sqlalchemy import select, tuple_
from sqlalchemy.orm import Session

from app.models import Product


def get_products(
    db: Session,
    limit: int,
    cursor: str | None = None,
    category: str | None = None,
) -> tuple[list[Product], str | None]:
    query = select(Product)

    if category:
        query = query.where(Product.category == category)

    if cursor is not None:
        decoded = base64.b64decode(cursor).decode()
        cursor_created_at_str, cursor_id_str = decoded.split("|")
        cursor_created_at = datetime.fromisoformat(cursor_created_at_str)
        cursor_id = int(cursor_id_str)

        query = query.where(
            tuple_(Product.created_at, Product.id)
            < (cursor_created_at, cursor_id)
        )

    query = query.order_by(
        Product.created_at.desc(),
        Product.id.desc(),
    ).limit(limit + 1)

    rows = db.execute(query).scalars().all()

    has_more = len(rows) > limit
    products = list(rows[:limit])

    next_cursor = None

    if has_more:
        last = products[-1]
        raw = f"{last.created_at.isoformat()}|{last.id}"
        next_cursor = base64.b64encode(raw.encode()).decode()

    return products, next_cursor