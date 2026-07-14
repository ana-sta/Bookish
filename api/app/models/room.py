from sqlalchemy import Column, Integer, String, Boolean, ForeignKey

from app.helpers.database import Base
from app.models.book import Book

class Room(Base):
    __tablename__ = "room"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(50), nullable=False)
    book = Column(Integer, ForeignKey("book.ISBN"))
    has_learing_space = Column(Boolean, default=False)
    is_archive = Column(Boolean, default=False)

    def __init__(self, name, book, has_learning_space, is_archive):
        self.name = name
        self.book = book
        self.has_learing_space = has_learning_space
        self.is_archive = is_archive

    def __repr__(self):
        return "<id {}>".format(self.id)

    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "book": self.book,
            "has_learning_space": self.has_learing_space,
            "is_archive": self.is_archive
        }