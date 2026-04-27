from pydantic import BaseModel, Field
from typing import Optional, List


# ── Review schemas ──────────────────────────────
class ReviewBase(BaseModel):
    reviewer: str
    rating: int = Field(..., ge=1, le=5)
    comment: str = ""

class ReviewCreate(ReviewBase):
    pass

class ReviewResponse(ReviewBase):
    id: int
    book_id: int
    class Config:
        from_attributes = True


# ── Book schemas ────────────────────────────────
class BookBase(BaseModel):
    title: str
    price: float = Field(..., gt=0)
    in_stock: bool = True

class BookCreate(BookBase):
    pass
    #author_id: int

class BookUpdate(BaseModel):
    title: Optional[str] = None
    price: Optional[float] = None
    in_stock: Optional[bool] = None

# Nested: book WITH its reviews embedded
class BookResponse(BookBase):
    id: int
    author_id: int
    reviews: List[ReviewResponse] = []
    class Config:
        from_attributes = True

# Flat: book WITHOUT reviews (used inside AuthorResponse)
class BookSummary(BookBase):
    id: int
    class Config:
        from_attributes = True


# ── Author schemas ──────────────────────────────
class AuthorBase(BaseModel):
    name: str
    bio: str = ""

class AuthorCreate(AuthorBase):
    pass

class AuthorUpdate(BaseModel):
    name: Optional[str] = None
    bio: Optional[str] = None

# Nested: author WITH their books
class AuthorResponse(AuthorBase):
    id: int
    books: List[BookResponse] = []
    class Config:
        from_attributes = True
