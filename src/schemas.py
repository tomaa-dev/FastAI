from pydantic import BaseModel
from datetime import datetime


class UserProfile(BaseModel):
    email: str
    isActive: bool
    profileId: str
    registeredAt: datetime
    updatedAt: datetime
    username: str
