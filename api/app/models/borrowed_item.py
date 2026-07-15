from sqlalchemy import Column, Integer, DateTime, ForeignKey

from app.helpers.database import Base
from app.models.book import Book
from app.models.employee import Employee

class BorrowedItem(Base):
    __tablename__ = "borrowed_item"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    book = Column(Integer, ForeignKey("book.ISBN"))
    date_of_borrowing = Column(DateTime)
    due_date = Column(DateTime)
    employee_in_charge = Column(Integer, ForeignKey("employee.id"))

    def __init__(self, book, date_of_borrowing, due_date, employee_in_charge):
        self.book = book
        self.date_of_borrowing = date_of_borrowing
        self.due_date = due_date
        self.employee_in_charge = employee_in_charge

    def __repr__(self):
        return "<id {}>".format(self.id)

    def serialize(self):
        return {
            "id": self.id,
            "book": self.book,
            "date_of_borrowing": self.date_of_borrowing,
            "due_date": self.due_date,
            "employee_in_charge": self.employee_in_charge
        }