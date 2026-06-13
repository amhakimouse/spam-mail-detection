from pydantic import BaseModel, Field

class PredictionRequest(BaseModel):
    message: str = Field(..., example="Free entry in 2 a wkly comp to win FA Cup final tkts 21st May 2005.")

class PredictionResponse(BaseModel):
    prediction: str
    is_spam: bool
    confidence: float
