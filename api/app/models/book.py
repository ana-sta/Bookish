from sqlalchemy import Column, Integer, String, Boolean, ForeignKey

from app.helpers.database import Base
from app.models.genre import Genre
from app.models.edition import Edition

class Book(Base):
    __tablename__ = "book"

    ISBN = Column(Integer, primary_key=True, index=True, autoincrement=True)
    title = Column(String(100), nullable=False)
    genre = Column(Integer, ForeignKey("Genre.id"))
    edition = Column(Integer, ForeignKey("Edition.id"))
    no_copies = Column(Integer, nullable=False, default=0)

    def __init__(self, title, genre, edition, no_copies):
        self.title = title
        self.genre = genre
        self.edition = edition
        self.no_copies = no_copies

    def __repr__(self):
        return "<ISBN {}>".format(self.ISBN)

    def serialize(self):
        return {
            "ISBN": self.ISBN,
            "title": self.title,
            "genre": self.genre,
            "edition": self.edition,
            "no_copies": self.no_copies
        }