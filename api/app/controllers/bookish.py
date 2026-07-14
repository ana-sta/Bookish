from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session as SessionType
from sqlalchemy import exists

from app.dependencies import get_db
from app.schemas.example import ExampleCreate
from app.models.example import Example

from app.schemas.book import BookCreate
from app.models.book import Book

from app.schemas.genre import GenreCreate
from app.models.genre import Genre

from app.schemas.edition import EditionCreate
from app.models.edition import Edition
 
router = APIRouter(tags=["health"])

@router.get("/health")
def health_check():
    return {"status": "ok"}

@router.post("/example", response_model=ExampleCreate)
def create_example(example: ExampleCreate, db: SessionType = Depends(get_db)):
    db_example = Example(example_field_1=example.example_field_1, example_field_2=example.example_field_2)
    db.add(db_example)
    db.commit()
    db.refresh(db_example)
    return db_example

@router.post("/add-book")
def add_book(book: BookCreate, db: SessionType = Depends(get_db)):
    genre_exists = db.query(exists().where(Genre.type == book.genre)).scalar()
    if not genre_exists:
        raise HTTPException(status_code=404, detail="Genre not found")
    
    edition_exists = db.query(exists().where(Edition.name == book.edition)).scalar()
    if not edition_exists:
        raise HTTPException(status_code=404, detail="Edition not found")

    genre = db.query(Genre).filter(Genre.type == book.genre).first()
    edition = db.query(Edition).filter(Edition.name == book.edition).first()

    db_book_entry = Book(ISBN=book.ISBN, title=book.title, genre=genre.id, edition=edition.id, number_of_copies=book.number_of_copies)
    db.add(db_book_entry)
    db.commit()
    db.refresh(db_book_entry)
    return {"status": "Book added"}

@router.post("/add-genre")
def add_genre(genre: GenreCreate, db: SessionType = Depends(get_db)):
    db_genre_entry = Genre(type=genre.type)
    genre_exists = db.query(exists().where(Genre.type == genre.type)).scalar()
    if genre_exists:
        raise HTTPException(status_code=409, detail="Genre already exists")
    else:
        db.add(db_genre_entry)
        db.commit()

    return {"status": "New genre added"}


@router.post("/add-edition")
def add_edition(edition: EditionCreate, db: SessionType = Depends(get_db)):
    db_edition_entry = Edition(name=edition.name)
    edition_exists = db.query(exists().where(Edition.name == edition.name)).scalar()
    if edition_exists:
        raise HTTPException(status_code=409, detail="Edition already exists")
    else:
        db.add(db_edition_entry)
        db.commit()

    return {"status": "New edition added"}


