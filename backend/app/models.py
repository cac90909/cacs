from sqlalchemy import Column, Integer, Float, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db import Base

class CoreEntry(Base):
    __tablename__ = "core_entries"

    id = Column(Integer, primary_key=True)
    entry_type = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    notes = Column(String, nullable=True)

    # This line establishes the one-to-one relationship with the Book model
    book = relationship("Book", back_populates="core", uselist=False)

class Book(Base):
    __tablename__ = "data_books"

    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    author = Column(String, nullable=False)
    rating = Column(Float)

    # This defines the foreign key relationship back to the core_entries table
    core_entry_id = Column(Integer, ForeignKey("core_entries.id"), nullable=False)
    
    # This completes the back-reference for the relationship
    core = relationship("CoreEntry", back_populates="book")