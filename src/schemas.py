from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, EmailStr, Field, HttpUrl


class UserProfile(BaseModel):
    email: EmailStr
    isActive: bool
    profileId: int
    registeredAt: datetime
    updatedAt: datetime
    username: str = Field(..., max_length=254)


class SiteCreateRequest(BaseModel):
    title: Optional[str] = Field(None, max_length=128, description="Название сайта")
    prompt: str = Field(..., min_length=1, description="Промпт для генерации")
    name: Optional[str] = Field(None, max_length=128)
    description: Optional[str] = None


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
    html_code_url: Optional[str] = Field(None, alias="htmlCodeUrl", description="Ссылка на HTML-код сайта для превью")
