# Bookstore API

A FastAPI REST API with nested associations: Authors → Books → Reviews.

## Project Structure

```
bookstore_api/
├── main.py            # App entry point
├── database.py        # SQLAlchemy engine & session
├── models.py          # ORM models (Author, Book, Review)
├── schemas.py         # Pydantic request/response schemas
├── dependencies.py    # DB session dependency
├── requirements.txt
└── routers/
    ├── __init__.py
    ├── authors.py     # /authors
    ├── books.py       # /authors/{author_id}/books
    └── reviews.py     # /authors/{author_id}/books/{book_id}/reviews
```

## Setup & Run

### 1. Create a virtual environment
```bash
python -m venv venv
```

### 2. Activate it
- **Windows:**  `venv\Scripts\activate`
- **Mac/Linux:** `source venv/bin/activate`

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the server
```bash
uvicorn main:app --reload
```

The API will be live at: **http://127.0.0.1:8000**

Interactive docs: **http://127.0.0.1:8000/docs**

---

## API Endpoints

### Authors
| Method | URL | Description |
|--------|-----|-------------|
| GET | `/authors/` | List all authors |
| GET | `/authors/{id}` | Get one author (with books) |
| POST | `/authors/` | Create an author |
| PATCH | `/authors/{id}` | Update an author |
| DELETE | `/authors/{id}` | Delete author (cascades to books & reviews) |

### Books
| Method | URL | Description |
|--------|-----|-------------|
| GET | `/authors/{author_id}/books/` | List books by author |
| GET | `/authors/{author_id}/books/{book_id}` | Get one book (with reviews) |
| POST | `/authors/{author_id}/books/` | Create a book |
| PATCH | `/authors/{author_id}/books/{book_id}` | Update a book |
| DELETE | `/authors/{author_id}/books/{book_id}` | Delete book |

### Reviews
| Method | URL | Description |
|--------|-----|-------------|
| GET | `/authors/{author_id}/books/{book_id}/reviews/` | List reviews |
| POST | `/authors/{author_id}/books/{book_id}/reviews/` | Add a review |
| DELETE | `/authors/{author_id}/books/{book_id}/reviews/{review_id}` | Delete a review |

---

## Quick Test (curl)

```bash
# Create an author
curl -X POST http://127.0.0.1:8000/authors/ \
  -H "Content-Type: application/json" \
  -d '{"name": "George Orwell", "bio": "English novelist"}'

# Create a book (use the author id returned above, e.g. 1)
curl -X POST http://127.0.0.1:8000/authors/1/books/ \
  -H "Content-Type: application/json" \
  -d '{"title": "1984", "price": 9.99, "author_id": 1}'

# Add a review (use book id, e.g. 1)
curl -X POST http://127.0.0.1:8000/authors/1/books/1/reviews/ \
  -H "Content-Type: application/json" \
  -d '{"reviewer": "Alice", "rating": 5, "comment": "A masterpiece!"}'

# Fetch the book with reviews embedded
curl http://127.0.0.1:8000/authors/1/books/1
```
