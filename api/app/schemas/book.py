from pydantic import BaseModel

class BookCreate(BaseModel):
    ISBN : int
    title : str
    genre : str
    edition : str
    number_of_copies : int