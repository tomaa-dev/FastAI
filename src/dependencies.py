from contextlib import asynccontextmanager

import aioboto3
import httpx
from fastapi import FastAPI

from src.env_settings import settings


class AppState:
    def __init__(self):
        self.s3_session: aioboto3.Session | None = None
        self.gotenberg_client: httpx.AsyncClient | None = None


state = AppState()


@asynccontextmanager
async def lifespan(app: FastAPI):
    state.s3_session = aioboto3.Session()
    state.gotenberg_client = httpx.AsyncClient(
        base_url=str(settings.gotenberg.URL),
        timeout=settings.gotenberg.TIMEOUT,
    )
    yield

    if state.gotenberg_client:
        await state.gotenberg_client.aclose()
    state.s3_session = None
