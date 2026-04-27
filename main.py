from fastapi import FastAPI
from database import engine, Base
from routers import authors, books, reviews

from fastapi.middleware.cors import CORSMiddleware

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Bookstore API", version="2.0")

app.include_router(authors.router)
app.include_router(books.router)
app.include_router(reviews.router)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # React dev server
    allow_methods=["*"],
    allow_headers=["*"],
)




