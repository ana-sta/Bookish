from pydantic import BaseModel

class EditionCreate(BaseModel):
    name : str