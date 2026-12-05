from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class UserProfile(BaseModel):
    email: str
    isActive: bool
    profileId: str
    registeredAt: datetime
    updatedAt: datetime
    username: str


class SiteCreateRequest(BaseModel):
    title: str
    prompt: str


class SiteResponse(BaseModel):
    site_id: str
    title: str
    prompt: str
    created_at: datetime
    updated_at: datetime
    html_url: str
    screenshot_url: str
