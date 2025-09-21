from pydantic import BaseModel, Field

# Shared properties for a book
class BookBase(BaseModel):
    title: str
    author: str
    rating: float = Field(ge=0, le=10)

# Properties to receive on item creation
class BookCreate(BookBase):
    pass

# Properties to return to client
class Book(BookBase):
    id: int
    core_entry_id: int

    class Config:
        from_attributes = True # Allows Pydantic to read data from ORM objects