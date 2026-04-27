from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import models, schemas
from dependencies import get_db

router = APIRouter(prefix="/authors/{author_id}/books", tags=["Books"])


def get_author_or_404(author_id: int, db: Session):
    author = db.query(models.Author).filter(models.Author.id == author_id).first()
    if not author:
        raise HTTPException(status_code=404, detail="Author not found")
    return author


@router.get("/", response_model=List[schemas.BookResponse])
def list_books(author_id: int, db: Session = Depends(get_db)):
    get_author_or_404(author_id, db)
    return db.query(models.Book).filter(models.Book.author_id == author_id).all()


@router.get("/{book_id}", response_model=schemas.BookResponse)
def get_book(author_id: int, book_id: int, db: Session = Depends(get_db)):
    book = db.query(models.Book).filter(
        models.Book.id == book_id,
        models.Book.author_id == author_id
    ).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book


@router.post("/", response_model=schemas.BookResponse, status_code=201)
def create_book(author_id: int, book: schemas.BookCreate, db: Session = Depends(get_db)):
    get_author_or_404(author_id, db)
    db_book = models.Book(**book.model_dump(), author_id=author_id)
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book


@router.patch("/{book_id}", response_model=schemas.BookResponse)
def update_book(author_id: int, book_id: int, book: schemas.BookUpdate, db: Session = Depends(get_db)):
    db_book = db.query(models.Book).filter(
        models.Book.id == book_id,
        models.Book.author_id == author_id
    ).first()
    if not db_book:
        raise HTTPException(status_code=404, detail="Book not found")
    for key, value in book.model_dump(exclude_unset=True).items():
        setattr(db_book, key, value)
    db.commit()
    db.refresh(db_book)
    return db_book


@router.delete("/{book_id}", status_code=204)
def delete_book(author_id: int, book_id: int, db: Session = Depends(get_db)):
    db_book = db.query(models.Book).filter(
        models.Book.id == book_id,
        models.Book.author_id == author_id
    ).first()
    if not db_book:
        raise HTTPException(status_code=404, detail="Book not found")
    db.delete(db_book)
    db.commit()
