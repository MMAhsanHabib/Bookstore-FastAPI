from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey, Text
from sqlalchemy.orm import relationship
from database import Base


class Author(Base):
    __tablename__ = "authors"

    id   = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    bio  = Column(Text, default="")

    # one Author → many Books
    books = relationship("Book", back_populates="author", cascade="all, delete-orphan")


class Book(Base):
    __tablename__ = "books"

    id        = Column(Integer, primary_key=True, index=True)
    title     = Column(String, nullable=False)
    price     = Column(Float)
    in_stock  = Column(Boolean, default=True)
    author_id = Column(Integer, ForeignKey("authors.id"), nullable=False)

    # many Books → one Author
    author  = relationship("Author", back_populates="books")
    # one Book → many Reviews
    reviews = relationship("Review", back_populates="book", cascade="all, delete-orphan")


class Review(Base):
    __tablename__ = "reviews"

    id       = Column(Integer, primary_key=True, index=True)
    reviewer = Column(String, nullable=False)
    rating   = Column(Integer)          # 1–5
    comment  = Column(Text, default="")
    book_id  = Column(Integer, ForeignKey("books.id"), nullable=False)

    book = relationship("Book", back_populates="reviews")
