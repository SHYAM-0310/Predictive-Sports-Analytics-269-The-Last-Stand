from pydantic import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    PROJECT_NAME: str = "CricketSense"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    
    # ML Model paths
    WIN_PROB_MODEL_PATH: str = "../ml/models/win_probability_model.pkl"
    MOMENTUM_MODEL_PATH: str = "../ml/models/momentum_model.pkl"
    PARTNERSHIP_MODEL_PATH: str = "../ml/models/partnership_model.pkl"
    
    # Database (optional)
    DATABASE_URL: Optional[str] = None
    
    # Security
    SECRET_KEY: str = "your-secret-key-here"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    class Config:
        env_file = ".env"

settings = Settings()