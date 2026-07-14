from sqlalchemy import Column, Integer, String, Boolean, ForeignKey

from app.helpers.database import Base

class Employee(Base):
    __tablename__ = "employee"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(50), nullable=False)
    surname = Column(String(50), nullable=False)
    work_email = Column(String(100), nullable=False)
    salary = Column(Integer, nullable=False)
    

    def __init__(self, name, surname, work_email, salary):
        self.name = name
        self.surname = surname
        self.work_email = work_email
        self.salary = salary

    def __repr__(self):
        return "<id {}>".format(self.id)

    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "surname": self.surname,
            "work_email": self.work_email,
            "salary": self.salary
        }