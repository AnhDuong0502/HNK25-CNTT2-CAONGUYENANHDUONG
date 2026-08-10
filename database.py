from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base


DATABASE_URL = "mysql+pymysql://root:123456/bookstore_db"

engine = create_engine(DATABASE_URL)
Base = declarative_base()

Sessionlocal = sessionmaker(autoflush=False, autocommit=False, bind=engine)


def get_db():
    db = Sessionlocal()
    try:
        yield db
    finally:
        db.close()
