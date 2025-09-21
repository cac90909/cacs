from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from typing import List

import app.crud as crud
import app.models as models
import app.schemas as schemas

from app.db import SessionLocal, engine
from fastapi.middleware.cors import CORSMiddleware

# This line was in create_db.py, but it's fine to have it here too.
# It ensures tables are created when the app starts if they don't exist.
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# This is the new CORS middleware section
origins = [
    "http://localhost:3000", # The origin for your Next.js app
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Dependency to get a DB session for each request
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/books/", response_model=schemas.Book)
def create_book_endpoint(book: schemas.BookCreate, db: Session = Depends(get_db)):
    return crud.create_book(db=db, book=book)

@app.get("/books/", response_model=List[schemas.Book])
def read_books_endpoint(db: Session = Depends(get_db)):
    books = crud.get_books(db)
    return books

@app.get("/")
def read_root():
    return {"message": "Personal Data Aggregator API is running."}