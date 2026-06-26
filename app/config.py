import os
from dotenv import load_dotenv
from typing import cast

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL is not set in the environment")

DATABASE_URL = cast(str, DATABASE_URL)