from pydantic import BaseModel, HttpUrl
from datetime import datetime
from typing import Optional


class URLCreate(BaseModel):
    url: HttpUrl
    expires_at: Optional[datetime] = None


class URLResponse(BaseModel):
    short_url: str


class URLStats(BaseModel):
    original_url: str
    clicks: int
    create_at: datetime
