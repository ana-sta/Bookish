from sqlalchemy import Column, Integer, String

from app.helpers.database import Base

class Genre(Base):
    __tablename__ = "genre"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    type = Column(String(50), nullable=False, unique=True)

    def __init__(self, type):
        self.type = type

    def __repr__(self):
        return "<id {}>".format(self.id)

    def serialize(self):
        return {
            "id": self.id,
            "type": self.type
        }