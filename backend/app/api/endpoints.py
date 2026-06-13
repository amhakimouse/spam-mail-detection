from fastapi import APIRouter, HTTPException, Depends
from app.schemas.predict import PredictionRequest, PredictionResponse
from app.ml.classifier import SpamClassifier
from app.core.config import settings
import os

router = APIRouter()

# Dependency to get the classifier
def get_classifier():
    # We resolve the path relative to the root of the backend directory
    # If running in Docker, these should be correct relative to /app
    model_path = settings.MODEL_PATH
    vec_path = settings.VECTORIZER_PATH
    
    # If we are running locally from backend/app
    if not os.path.exists(model_path):
        model_path = os.path.join("..", model_path)
        vec_path = os.path.join("..", vec_path)
        
    try:
        classifier = SpamClassifier(model_path, vec_path)
        return classifier
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Model loading error: {str(e)}")

@router.post("/predict", response_model=PredictionResponse)
async def predict_spam(
    request: PredictionRequest,
    classifier: SpamClassifier = Depends(get_classifier)
):
    try:
        result = classifier.predict(request.message)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction error: {str(e)}")

@router.get("/health")
async def health_check():
    return {"status": "healthy", "project": settings.PROJECT_NAME}
