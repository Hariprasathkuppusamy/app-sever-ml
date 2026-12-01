from fastapi import APIRouter
from app.models.schemas import PredictRequest, PredictResponse
from app.services.recommender import reply_to_customer

router = APIRouter()


@router.post('/predict', response_model=PredictResponse)
def predict(request: PredictRequest) -> PredictResponse:
    return reply_to_customer(request.prompt, request.books)
