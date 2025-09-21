from sqlalchemy.orm import Session
import app.models as models
import app.schemas as schemas

def get_books(db: Session):
    return db.query(models.Book).all()

def create_book(db: Session, book: schemas.BookCreate):
    # First, create the CoreEntry
    core_entry = models.CoreEntry(entry_type="BOOK", notes="Created via API")
    db.add(core_entry)
    db.commit()
    db.refresh(core_entry)

    # Now, create the Book, linking it to the CoreEntry
    db_book = models.Book(
        title=book.title,
        author=book.author,
        rating=book.rating,
        core_entry_id=core_entry.id
    )
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book