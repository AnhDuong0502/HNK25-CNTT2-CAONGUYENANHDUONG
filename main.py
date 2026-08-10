from fastapi import FastAPI
from database import Base, engine
from app.router.books import router as book_router
from app.router.category import router as category_router


Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(book_router)
app.include_router(category_router)
