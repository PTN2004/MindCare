from langchain_community.chat_models import ChatOllama
from langchain_together import ChatTogether
from langchain_google_genai import ChatGoogleGenerativeAI

from src.config import settings


class LLMService:
    def __init__(self, provider: str, model_name: str):

        self.provider = provider or settings.PROVIDER
        self.model_name = model_name or settings.MODEL_NAME

    def _load_model(self):
        if self.provider.lower() == "gemini":
            return ChatGoogleGenerativeAI(
                model=self.model_name,
                google_api_key=settings.GEMINI_API_KEY,
                temperature=settings.TEMPERATURE
            )
        elif self.provider.lower() == "together":
            return ChatTogether(
                model=self.model_name,
                together_api_key=settings.TOGETHER_API_KEY,
                temperature=settings.TEMPERATURE
            )

        elif self.provider.lower() == "ollama":
            return ChatOllama(
                model=self.model_name,
                temperature=settings.TEMPERATURE
            )
        else:
            raise ValueError(f"Provider `{self.provider}` không được hỗ trợ.")
        
    def get_model(self):
        return self._load_model()


