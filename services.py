from sqlalchemy.orm import Session
from models import BookModel
from schemas import BookCreateSchema, BookUpdateSchema

def get_all_books(db: Session):
    return db.query(BookModel).all()

def get_book_by_id(db: Session, book_id: int):
    return db.query(BookModel).filter(BookModel.id == book_id).first()

def create_book(db: Session, book_in: BookCreateSchema):
    new_book = BookModel(
        title=book_in.title,
        author=book_in.author,
        price=book_in.price,
        quantity=book_in.quantity
    )
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return new_book

def update_book(db: Session, book_id: int, book_in: BookUpdateSchema):
    db_book = get_book_by_id(db, book_id)
    if not db_book:
        return None
    if book_in.title is not None:
        db_book.title = book_in.title
    if book_in.author is not None:
        db_book.author = book_in.author
    if book_in.price is not None:
        db_book.price = book_in.price
    if book_in.quantity is not None:
        db_book.quantity = book_in.quantity
    db.commit()
    db.refresh(db_book)
    return db_book

def delete_book(db: Session, book_id: int) -> bool:
    db_book = get_book_by_id(db, book_id)
    if not db_book:
        return False
    db.delete(db_book)
    db.commit()
    return True
