from pydantic import BaseModel, Field


class categoryModel(BaseModel):
    id: int
    name: str
