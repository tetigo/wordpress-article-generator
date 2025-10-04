from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    database_url: str = "sqlite:///./wordpress_generator.db"
    secret_key: str = "your-secret-key-change-in-production"
    openai_api_key: str = ""
    openrouter_api_key: str = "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"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    
    class Config:
        env_file = ".env"

settings = Settings()
