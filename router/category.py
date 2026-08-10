from fastapi import APIRouter, status, HTTPException, Depends
from app.shema.category import categoryResponse
from sqlalchemy.orm import Session
from database import get_db

from app.service.category import delete_category

router = APIRouter(prefix="/Category/V1", tags="Category")


@router.delete("/categories/{id}", response_model=categoryResponse)
def de_category(id: int, db: Session = Depends(get_db)):
    de_book = delete_category(id=id, db=db)

    return {
        "statusCode": 200,
        "error": None,
        "message": "Xóa thể loại sách thành công",
        "data": de_book,
    }
