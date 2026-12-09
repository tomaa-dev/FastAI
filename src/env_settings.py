from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import SecretStr, PositiveInt


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    DEBUG: bool = False

    DEEPSEEK_API_KEY: SecretStr
    DEEPSEEK_BASE_URL: str
    DEEPSEEK_MODEL: str
    DEEPSEEK_MAX_CONNECTIONS: PositiveInt | None = None
    DEEPSEEK_TIMEOUT: PositiveInt = 20

    UNSPLASH_API_KEY: SecretStr
    UNSPLASH_MAX_CONNECTIONS: PositiveInt = 5
    UNSPLASH_TIMEOUT: PositiveInt = 100


settings = Settings()

if __name__ == "__main__":
    print(settings.model_dump_json(indent=2))
