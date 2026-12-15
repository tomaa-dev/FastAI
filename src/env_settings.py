from typing import Literal

from pydantic import HttpUrl, NonNegativeInt, PositiveInt, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class DeepSeekSettings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="DEEPSEEK_", env_file=".env", extra="ignore")

    API_KEY: SecretStr
    BASE_URL: HttpUrl
    MODEL: str
    MAX_CONNECTIONS: PositiveInt | None = None
    TIMEOUT: PositiveInt = 20
    MAX_TOKENS: PositiveInt = 8192


class UnsplashSettings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="UNSPLASH_", env_file=".env", extra="ignore")

    API_KEY: SecretStr
    MAX_CONNECTIONS: PositiveInt = 5
    TIMEOUT: PositiveInt = 100


class S3Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="S3_", env_file=".env", extra="ignore")

    ENDPOINT_URL: HttpUrl
    ACCESS_KEY: SecretStr
    SECRET_KEY: SecretStr
    BUCKET_NAME: str
    TIMEOUT: PositiveInt = 10
    MAX_CONNECTIONS: PositiveInt = 5


class GotenbergSettings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="GOTENBERG_", env_file=".env", extra="ignore")

    URL: HttpUrl
    SCREENSHOT_WIDTH: PositiveInt = 1280
    SCREENSHOT_FORMAT: Literal["png"] = "png"
    MAX_CONNECTIONS: PositiveInt = 5
    TIMEOUT: PositiveInt = 30
    WAIT_DELAY: NonNegativeInt = 8


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    DEBUG: bool = False

    deepseek: DeepSeekSettings = DeepSeekSettings()
    unsplash: UnsplashSettings = UnsplashSettings()
    s3: S3Settings = S3Settings()
    gotenberg: GotenbergSettings = GotenbergSettings()


settings = Settings()
