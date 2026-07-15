from sqlalchemy import Column, Integer, String

from app.helpers.database import Base

class Author(Base):
    __tablename__ = "author"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(50), nullable=False)
    surname = Column(String(50), nullable=False)
    gender = Column(String(10), nullable=False)
    

    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender

    def __repr__(self):
        return "<id {}>".format(self.id)

    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "surname": self.surname,
            "gender": self.gender
        }