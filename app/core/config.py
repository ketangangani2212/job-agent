from typing import Optional
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "Job Agent"
    openai_api_key: Optional[str] = None  # later for LLM

    class Config:
        env_file = ".env"

settings = Settings()
