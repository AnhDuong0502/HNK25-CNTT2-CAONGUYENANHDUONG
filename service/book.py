from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.books import BookModel
from app.shema.book import boookCreate
from app.models.catergories import CategoryModel


def get_book(db: Session):
    books = db.query(BookModel).all()
    if not books:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="không tìm thấy danh sách sách",
        )
    return books


def create_book(book: boookCreate, db: Session):
    exist = db.query(CategoryModel).filter(CategoryModel.id == book.id).first()
    if exist is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="không tìm thấy thể loại sách muốn thêm",
        )

    code = db.query(BookModel).filter(BookModel.book_code == book.book_code).first()
    if code:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Trùng mã sách",
        )

    new_book = BookModel(**book.model_dump())

    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return new_book


def delete_book(id: int, db: Session):
    de_book = db.query(BookModel).filter(BookModel.id == id).first()
    if de_book is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="không tìm thấy thể loại sách muốn xóa",
        )
    db.delete(de_book)
    db.commit()
    return de_book
