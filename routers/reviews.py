from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import models, schemas
from dependencies import get_db

router = APIRouter(
    prefix="/authors/{author_id}/books/{book_id}/reviews",
    tags=["Reviews"]
)


def get_book_or_404(author_id: int, book_id: int, db: Session):
    book = db.query(models.Book).filter(
        models.Book.id == book_id,
        models.Book.author_id == author_id
    ).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book


@router.get("/", response_model=List[schemas.ReviewResponse])
def list_reviews(author_id: int, book_id: int, db: Session = Depends(get_db)):
    get_book_or_404(author_id, book_id, db)
    return db.query(models.Review).filter(models.Review.book_id == book_id).all()


@router.post("/", response_model=schemas.ReviewResponse, status_code=201)
def create_review(author_id: int, book_id: int, review: schemas.ReviewCreate, db: Session = Depends(get_db)):
    get_book_or_404(author_id, book_id, db)
    db_review = models.Review(**review.model_dump(), book_id=book_id)
    db.add(db_review)
    db.commit()
    db.refresh(db_review)
    return db_review


@router.delete("/{review_id}", status_code=204)
def delete_review(author_id: int, book_id: int, review_id: int, db: Session = Depends(get_db)):
    get_book_or_404(author_id, book_id, db)
    review = db.query(models.Review).filter(
        models.Review.id == review_id,
        models.Review.book_id == book_id
    ).first()
    if not review:
        raise HTTPException(status_code=404, detail="Review not found")
    db.delete(review)
    db.commit()
