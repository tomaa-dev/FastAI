from pydantic import PositiveInt, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    DEBUG: bool = False

    DEEPSEEK_API_KEY: SecretStr
    DEEPSEEK_BASE_URL: str
    DEEPSEEK_MODEL: str
    DEEPSEEK_MAX_CONNECTIONS: PositiveInt | None = None
    DEEPSEEK_TIMEOUT: PositiveInt = 20
    DEEPSEEK_MAX_TOKENS: int = 8192

    UNSPLASH_API_KEY: SecretStr
    UNSPLASH_MAX_CONNECTIONS: PositiveInt = 5
    UNSPLASH_TIMEOUT: PositiveInt = 100

    S3_ENDPOINT_URL: str
    S3_ACCESS_KEY: SecretStr
    S3_SECRET_KEY: SecretStr
    S3_BUCKET_NAME: str
    S3_TIMEOUT: int = 10
    S3_MAX_CONNECTIONS: int = 5

    GOTENBERG_URL: str
    GOTENBERG_SCREENSHOT_WIDTH: int = 1280
    GOTENBERG_SCREENSHOT_FORMAT: str = "png"
    GOTENBERG_MAX_CONNECTIONS: int = 5
    GOTENBERG_TIMEOUT: int = 30
    GOTENBERG_WAIT_DELAY: int = 8


settings = Settings()


if __name__ == "__main__":
    print(settings.model_dump_json(indent=2))

