from fastapi import APIRouter
from app.models.schemas import PredictRequest, PredictResponse
from app.services.chroma_service import ChromaServiceHelper
import uuid

router = APIRouter()
chroma_service = ChromaServiceHelper()

@router.post("/predict", response_model=PredictResponse)
def predict(request: PredictRequest):
    # Perform a dummy prediction
    dummy_prediction = f"Hello from ML Server. You said: '{request.prompt}'"
    
    # Sample vector search logic
    # Create sample vectors in code (no embedding model)
    sample_vector = [0.1, 0.2, 0.3, 0.4]
    
    # Insert a sample vector to simulate some state
    chroma_service.insert_vector(
        point_id="1", 
        vector=[0.1, 0.2, 0.3, 0.4], 
        payload={"text": "Sample DB Entry"}
    )
    
    # Search the vector
    results = chroma_service.search_vector(vector=sample_vector)
    db_context = results[0]["payload"].get("text", "No context") if results else "No context"
    
    # Combine results
    final_prediction = f"{dummy_prediction} (Chroma context: {db_context})"
    
    return PredictResponse(prediction=final_prediction)
