# Configuration settings for the application
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    DATABASE_URL: str 
    CELERY_BROKER_URL: str 
    CELERY_RESULT_BACKEND: str 

    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()
