import os

from dotenv import load_dotenv
from pydantic_settings import BaseSettings

load_dotenv()

class Settings(BaseSettings):
    INDEX_STORE: str = "data/index"
    DATA_PATH: str = "data/raw"
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "your_gemini_key")
    TOGETHER_API_KEY: str = os.getenv("TOGETHER_API_KEY", "your_together_key")
    GROQ_API_KEY: str = os.getenv("GROQ_API_KEY", "your_groq_key")
    PROVIDER: str = os.getenv("LLM_PROVIDER", "gemini")  #
    MODEL_NAME: str = os.getenv("LLM_MODEL_NAME", "gemini-2.0-flash") 
    
    TEMPERATURE: float = 0.7
    
    POSTGRES_URL: str = "postgresql://phamtu:Tu522004*@localhost:5432/mindcare"
    
settings = Settings()