# Product Browser API

This is my solution for the CodeVector Backend Internship assignment.

The project is built using FastAPI and PostgreSQL. It supports browsing a large product dataset using cursor-based pagination and filtering products by category.

## Tech Stack

* Python
* FastAPI
* SQLAlchemy
* PostgreSQL (Supabase)

## Features

* Browse products ordered by newest first
* Cursor-based pagination
* Filter by category
* Seed script to generate 200,000 products
* Swagger API documentation

## Project Setup

Clone the repository:

```bash
git clone https://github.com/tanmaynag12/codevectorassesment.git
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Create a `.env` file and add your database URL:

```env
DATABASE_URL=your_database_url
```

Run the API:

```bash
uvicorn app.main:app --reload
```

Open Swagger:

```
http://127.0.0.1:8000/docs
```

## Seed the Database

To generate the sample data:

```bash
python seed.py
```

This creates 200,000 products with random names, categories, prices and timestamps.

## API

### GET /products

Query Parameters:

* `limit` (1–100)
* `cursor`
* `category`

Example:

```
GET /products?limit=20
```

To get the next page, use the `next_cursor` returned in the previous response.

## Why Cursor Pagination?

I used cursor-based pagination instead of offset pagination because it performs better on large datasets and avoids duplicate or skipped records if new products are added while users are browsing.

## Future Improvements

* Add unit tests
* Docker support
* Product search
* Authentication
