from pydantic import BaseModel

class GenreCreate(BaseModel):
    type : str