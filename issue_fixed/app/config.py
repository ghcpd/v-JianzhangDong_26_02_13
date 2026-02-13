from pydantic_settings import BaseSettings
from pydantic import ConfigDict
from functools import lru_cache


class Settings(BaseSettings):
    app_name: str = "FastDataProcessor"
    retry_count: int = 3

    model_config = ConfigDict(env_file=".env")


@lru_cache()
def get_settings():
    return Settings()
