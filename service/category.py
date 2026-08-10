from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.books import BookModel
from app.shema.book import boookCreate
from app.models.catergories import CategoryModel


def delete_category(id: int, db: Session):
    de_category = db.query(CategoryModel).filter(CategoryModel.id == id).first()
    if de_category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="không tìm thấy thể loại sách muốn xóa",
        )
    book_in_ca = db.query(BookModel).filter(BookModel.category_id == id).first()
    if book_in_ca:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="không thể xóa vì có sách thuộc thể loại này",
        )
    db.delete(de_category)
    db.commit()
    return de_category
