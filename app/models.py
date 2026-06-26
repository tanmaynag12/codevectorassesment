from sqlalchemy import Column, BigInteger, Text, Numeric, DateTime, Index

from app.database import Base


class Product(Base):
    __tablename__ = "products"

    id = Column(BigInteger, primary_key=True)
    name = Column(Text, nullable=False)
    category = Column(Text, nullable=False)
    price = Column(Numeric(10, 2), nullable=False)
    created_at = Column(DateTime, nullable=False)
    updated_at = Column(DateTime, nullable=False)

    __table_args__ = (
        Index("ix_products_created_at_id", created_at.desc(), id.desc()),
        Index("ix_products_category_created_at_id", category, created_at.desc(), id.desc()),
    )