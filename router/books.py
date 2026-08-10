from fastapi import APIRouter, status, HTTPException, Depends
from sqlalchemy.orm import Session
from database import get_db
from app.service.book import delete_book, create_book, get_book

from app.shema.book import boookCreate, bookRespone

router = APIRouter(prefix="/Book/V1", tags="Books")


@router.get("/books", response_model=bookRespone)
def get_list_book(db: Session = Depends(get_db)):
    list_book = get_book(db=db)

    return {
        "statusCode": 200,
        "error": None,
        "message": "Lấy danh sách thành công",
        "data": list_book,
    }


@router.post("/books", response_model=bookRespone)
def cre_book(book: boookCreate, db: Session = Depends(get_db)):
    new_book = create_book(book=book, db=db)

    return {
        "statusCode": 201,
        "error": None,
        "message": "Tạo sách mới thành công",
        "data": new_book,
    }
