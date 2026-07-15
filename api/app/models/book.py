from sqlalchemy import Column, Integer, String, ForeignKey

from app.helpers.database import Base
from app.models.genre import Genre
from app.models.edition import Edition

class Book(Base):
    __tablename__ = "book"

    ISBN = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)
    genre = Column(Integer, ForeignKey("genre.id"))
    edition = Column(Integer, ForeignKey("edition.id"))
    number_of_copies = Column(Integer, nullable=False, default=0)

    def __init__(self, ISBN, title, genre, edition, number_of_copies):
        self.ISBN = ISBN
        self.title = title
        self.genre = genre
        self.edition = edition
        self.number_of_copies = number_of_copies

    def __repr__(self):
        return "<ISBN {}>".format(self.ISBN)

    def serialize(self):
        return {
            "ISBN": self.ISBN,
            "title": self.title,
            "genre": self.genre,
            "edition": self.edition,
            "number_of_copies": self.number_of_copies
        }
    