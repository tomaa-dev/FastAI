from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class UserProfile(BaseModel):
    email: str
    isActive: bool
    profileId: str
    registeredAt: datetime
    updatedAt: datetime
    username: str


class SiteCreateRequest(BaseModel):
    title: Optional[str] = Field(None, max_length=128, description="Название сайта")
    prompt: str = Field(..., min_length=1, description="Промпт для генерации")
    name: Optional[str] = Field(None, max_length=128)
    description: Optional[str] = None


class GenerateRequest(BaseModel):
    prompt: str = Field(..., min_length=1, description="Промпт для генерации")


class SiteResponse(BaseModel):
    id: str = Field(..., description="ID сайта")
    site_id: str = Field(..., description="Уникальный ID сайта")
    title: str = Field(..., description="Название сайта")
    prompt: str = Field(..., description="Промпт для генерации")
    created_at: datetime = Field(..., description="Дата создания")
    updated_at: datetime = Field(..., description="Дата обновления")
    html_url: str = Field(..., description="Ссылка на HTML-код")
    screenshot_url: str = Field(..., description="Ссылка на скриншот")
    htmlCodeUrl: Optional[str] = Field(None, description="Ссылка на HTML-код сайта для превью")
