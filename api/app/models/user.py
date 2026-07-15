from sqlalchemy import Column, Integer, String, ForeignKey

from app.helpers.database import Base
from app.models.borrowed_item import BorrowedItem

class User(Base):
    __tablename__ = "user"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    username = Column(String(100), nullable=False)
    email = Column(String(100), nullable=False)
    password = Column(String(100), nullable=False)
    borrowed_item = Column(Integer, ForeignKey("borrowed_item.id"))
    
    def __init__(self, username, email, password, burrowed_item):
        self.username = username
        self.email = email
        self.password = password
        self.burrowed_item = burrowed_item

    def __repr__(self):
        return "<id {}>".format(self.id)

    def serialize(self):
        return {
            "id": self.id,
            "username": self.username,
            "email": self.email,
            "password": self.password,
            "borrowed_item": self.borrowed_item
        }