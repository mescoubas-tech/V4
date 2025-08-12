from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    APP_ENV: str = "production"
    HOST: str = "0.0.0.0"
    PORT: int = 8080
    MODEL_DIR: str = "./data"
    RULES_PATH: str = "./app/core/csi_rules.yaml"
    LEARNING_DB: str = "./data/learning_db.json"
    LOG_LEVEL: str = "INFO"

    class Config:
        env_file = ".env"
        extra = "ignore"

@lru_cache
def get_settings() -> Settings:
    return Settings()
