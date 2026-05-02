from functools import lru_cache
from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    # APP
    ENV:      str = "dev"
    APP_NAME: str = "LLM Wrapper API"
    BASE_URL: str = "http://localhost:8000"
    CORS_ORIGINS: List[str] = ["http://localhost:5173"]

    # DATABASE
    DATABASE_URL: str

    # JWT
    JWT_SECRET_KEY:                  str
    JWT_ALGORITHM:                   str = "HS256"
    JWT_ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    # OPENAI
    OPENAI_API_KEY:  str
    DEFAULT_MODEL:   str = "gpt-4o-mini"
    ALLOWED_MODELS:  List[str] = ["gpt-4o-mini", "gpt-4o", "gpt-3.5-turbo"]

    # REDIS
    REDIS_URL: str = "redis://localhost:6379"

    # RATE LIMITING
    RATE_LIMIT_REQUESTS_PER_MINUTE: int = 20
    RATE_LIMIT_TOKENS_PER_DAY:      int = 100000

    # CONVERSATION
    MAX_CONVERSATION_HISTORY: int = 20
    MAX_TOKENS_PER_REQUEST:   int = 4000

    @field_validator("CORS_ORIGINS", "ALLOWED_MODELS", mode="before")
    @classmethod
    def parse_list(cls, v):
        if isinstance(v, str):
            return [i.strip() for i in v.split(",")]
        return v

    @property
    def is_dev(self) -> bool:
        return self.ENV == "dev"

    @property
    def is_production(self) -> bool:
        return self.ENV == "prod"


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()