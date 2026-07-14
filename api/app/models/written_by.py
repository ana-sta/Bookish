from sqlalchemy import Column, Integer, String, ForeignKey

from app.helpers.database import Base
from app.models.book import Book
from app.models.author import Author

class WrittenBy(Base):
    __tablename__ = "written_by"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    book = Column(Integer, ForeignKey("Book.ISBN"))
    author = Column(Integer, ForeignKey("Author.id"))

    def __init__(self, book, author):
        self.book = book
        self.author = author

    def __repr__(self):
        return "<id {}>".format(self.id)

    def serialize(self):
        return {
            "id": self.id,
            "book": self.book,
            "author": self.author
        }