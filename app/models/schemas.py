from pydantic import BaseModel

class PredictRequest(BaseModel):
    prompt: str

class PredictResponse(BaseModel):
    prediction: str
