import random
from datetime import datetime, timedelta

from sqlalchemy import insert

from app.database import engine
from app.models import Product

CATEGORIES = [
    "Electronics",
    "Books",
    "Clothing",
    "Home",
    "Sports",
    "Beauty",
    "Toys",
    "Groceries",
    "Furniture",
    "Automotive",
]

ADJECTIVES = [
    "Premium",
    "Classic",
    "Smart",
    "Compact",
    "Deluxe",
    "Portable",
    "Modern",
    "Essential",
    "Rustic",
    "Eco",
    "Vintage",
    "Heavy-Duty",
    "Wireless",
    "Ultra",
    "Slim",
    "Pro",
    "Everyday",
    "All-Purpose",
    "Outdoor",
]

PRODUCT_TYPES = [
    "Laptop",
    "Speaker",
    "T-Shirt",
    "Sofa",
    "Sneakers",
    "Lamp",
    "Backpack",
    "Watch",
    "Blender",
    "Headphones",
    "Monitor",
    "Jacket",
    "Desk",
    "Chair",
    "Mug",
    "Bottle",
    "Tent",
    "Helmet",
    "Charger",
    "Keyboard",
]

TOTAL_PRODUCTS = 200_000
BATCH_SIZE = 5000


def random_created_at():
    now = datetime.now()
    two_years_ago = now - timedelta(days=730)
    random_seconds = random.randint(0, int((now - two_years_ago).total_seconds()))
    return two_years_ago + timedelta(seconds=random_seconds)


def generate_row():
    created_at = random_created_at()
    return {
        "name": f"{random.choice(ADJECTIVES)} {random.choice(PRODUCT_TYPES)}",
        "category": random.choice(CATEGORIES),
        "price": round(random.uniform(10.00, 5000.00), 2),
        "created_at": created_at,
        "updated_at": created_at,
    }


def seed():
    with engine.begin() as connection:
        for batch_start in range(0, TOTAL_PRODUCTS, BATCH_SIZE):
            batch_size = min(BATCH_SIZE, TOTAL_PRODUCTS - batch_start)
            rows = [generate_row() for _ in range(batch_size)]
            connection.execute(insert(Product), rows)
            print(f"Inserted {batch_start + batch_size} / {TOTAL_PRODUCTS}")


if __name__ == "__main__":
    seed()