from pydantic_settings import BaseSettings
from pydantic import SecretStr, PositiveInt


class Settings(BaseSettings):
    DEBUG: bool = False
    DEEPSEEK_API_KEY: SecretStr
    DEEPSEEK_MAX_CONNECTIONS: int = 5

    UNSPLASH_API_KEY: SecretStr
    UNSPLASH_MAX_CONNECTIONS: PositiveInt = 5
    UNSPLASH_TIMEOUT: int = 20

    class Config:
        env_file = ".env"

settings = Settings()


print(settings.model_dump_json(indent=2))
