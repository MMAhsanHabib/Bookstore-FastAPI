"""
Run this once to populate the DB with sample data:
    python seed.py
"""
from database import SessionLocal, engine, Base
import models

Base.metadata.create_all(bind=engine)

db = SessionLocal()

# Authors
author1 = models.Author(name="George Orwell", bio="English novelist and essayist.")
author2 = models.Author(name="J.K. Rowling", bio="British author of the Harry Potter series.")
author3 = models.Author(name="Frank Herbert", bio="American science fiction author of the Dune series.")
db.add_all([author1, author2, author3])
db.commit()
db.refresh(author1)
db.refresh(author2)
db.refresh(author3)

# Books
book1 = models.Book(title="1984",                price=9.99,  in_stock=True,  author_id=author1.id)
book2 = models.Book(title="Animal Farm",          price=7.49,  in_stock=True,  author_id=author1.id)
book3 = models.Book(title="Harry Potter and the Philosopher's Stone", price=12.99, in_stock=True,  author_id=author2.id)
book4 = models.Book(title="Harry Potter and the Chamber of Secrets",  price=12.99, in_stock=False, author_id=author2.id)
book5 = models.Book(title="Dune",                price=14.99, in_stock=True,  author_id=author3.id)
db.add_all([book1, book2, book3, book4, book5])
db.commit()
db.refresh(book1)
db.refresh(book2)
db.refresh(book3)
db.refresh(book5)

# Reviews
db.add_all([
    models.Review(reviewer="Alice",   rating=5, comment="A masterpiece of dystopian fiction.", book_id=book1.id),
    models.Review(reviewer="Bob",     rating=4, comment="Disturbing but brilliant.",            book_id=book1.id),
    models.Review(reviewer="Carol",   rating=5, comment="A timeless allegory.",                 book_id=book2.id),
    models.Review(reviewer="Dan",     rating=5, comment="Magical from start to finish.",        book_id=book3.id),
    models.Review(reviewer="Eve",     rating=5, comment="Epic world-building. Nothing else like it.", book_id=book5.id),
    models.Review(reviewer="Frank",   rating=4, comment="Dense but rewarding.",                 book_id=book5.id),
])
db.commit()
db.close()

print("✅ Sample data seeded successfully!")
print("   - 3 Authors")
print("   - 5 Books")
print("   - 6 Reviews")
