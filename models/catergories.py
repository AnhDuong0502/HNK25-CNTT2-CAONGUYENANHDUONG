from sqlalchemy import Column, String, Integer
from sqlalchemy.orm import relationship
from database import Base


class CategoryModel(Base):
    __tablename__ = "Category"
    id = Column(Integer, primary_key=True)
    name = Column(String(50), unique=True, nullable=False)
    book = relationship("BookModel", back_populates="category")
