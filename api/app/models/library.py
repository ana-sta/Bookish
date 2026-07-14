from sqlalchemy import Column, Integer, String, ForeignKey

from app.helpers.database import Base
from app.models.room import Room
from app.models.employee import Employee

class Library(Base):
    __tablename__ = "library"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    room = Column(Integer, ForeignKey("Room.id"))
    employee = Column(Integer, ForeignKey("Employee.id"))

    def __init__(self, room, employee):
        self.room = room
        self.employee = employee

    def __repr__(self):
        return "<id {}>".format(self.id)

    def serialize(self):
        return {
            "id": self.id,
            "room": self.room,
            "employee": self.employee
        }