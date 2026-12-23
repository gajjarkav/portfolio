from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional
from pydantic import Field
from functools import lru_cache


class Settings(BaseSettings):

    model_config = SettingsConfigDict(
        extra="ignore",
        env_file=".env"
    )

    APP_VERSION: str = Field(default="2.0.1")



@lru_cache
def get_settings() -> Settings:
    return Settings()
    