from sqlalchemy import Column, String, Integer, Float, ForeignKey
from sqlalchemy.orm import relationship
from database import Base


class BookModel(Base):
    __tablename__ = "Book"
    id = Column(Integer, primary_key=True)
    book_code = Column(String(10), unique=True, nullable=False)
    price = Column(Float, nullable=False)
    category_id = Column(Integer, ForeignKey(""))
