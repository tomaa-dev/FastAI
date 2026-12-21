from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field, HttpUrl


class UserProfile(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    email: EmailStr
    is_active: bool = Field(..., alias="isActive")
    profile_id: int = Field(..., alias="profileId")
    registered_at: datetime = Field(..., alias="registeredAt")
    updated_at: datetime = Field(..., alias="updatedAt")
    username: str = Field(..., max_length=254)


class SiteCreateRequest(BaseModel):
    title: str | None = Field(None, max_length=128, description="Название сайта")
    prompt: str = Field(..., min_length=1, description="Промпт для генерации")
    name: str | None = Field(None, max_length=128)
    description: str | None = None


class GenerateRequest(BaseModel):
    prompt: str = Field(..., min_length=1, description="Промпт для генерации")


class SiteResponse(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str = Field(..., description="ID сайта")
    site_id: str = Field(..., alias="siteId", description="Уникальный ID сайта")
    title: str = Field(..., description="Название сайта")
    prompt: str = Field(..., description="Промпт для генерации")
    created_at: datetime = Field(..., alias="createdAt", description="Дата создания")
    updated_at: datetime = Field(..., alias="updatedAt", description="Дата обновления")
    html_url: HttpUrl = Field(..., alias="htmlUrl", description="Ссылка на HTML-код")
    screenshot_url: HttpUrl = Field(..., alias="screenshotUrl", description="Ссылка на скриншот")
    html_code_url: HttpUrl | None = Field(None, alias="htmlCodeUrl", description="Ссылка на HTML-код сайта для превью")
