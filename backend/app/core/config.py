from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    API_V1_STR: str = "/api/v1"
    PROJECT_NAME: str = "Spam Mail Detection"
    
    # Model paths
    MODEL_PATH: str = "models/model.joblib"
    VECTORIZER_PATH: str = "models/vectorizer.joblib"
    
    # CORS
    BACKEND_CORS_ORIGINS: List[str] = ["*"]

    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
