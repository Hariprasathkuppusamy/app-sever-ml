from pydantic import BaseModel, Field


class Book(BaseModel):
    id: int
    title: str
    author: str
    genre: str
    description: str
    price: float


class PredictRequest(BaseModel):
    prompt: str = Field(min_length=1, max_length=500)
    books: list[Book] = []


class PredictResponse(BaseModel):
    reply: str
    recommendedBookIds: list[int] = []
