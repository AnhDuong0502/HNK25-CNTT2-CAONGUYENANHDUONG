from pydantic import BaseModel, Field
from app.shema.category import categoryResponse


class boookCreate(BaseModel):
    book_code: str = Field(..., le=10)
    price: int = Field(..., le=0)
    category_id: int = Field(..., le=0)


class bookRespone(BaseModel):
    id: int
    book_code: str
    price: int
    category: categoryResponse
