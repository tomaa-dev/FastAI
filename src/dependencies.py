from contextlib import AsyncExitStack, asynccontextmanager

import aioboto3
import httpx
from fastapi import FastAPI
from html_page_generator import AsyncDeepseekClient, AsyncUnsplashClient

from src.env_settings import settings


class AppState:
    def __init__(self):
        self.s3_client = None
        self.gotenberg_client: httpx.AsyncClient | None = None


state = AppState()


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with AsyncExitStack() as stack:
        session = aioboto3.Session()

        state.s3_client = await stack.enter_async_context(
            session.client(
                "s3",
                endpoint_url=str(settings.s3.ENDPOINT_URL),
                aws_access_key_id=settings.s3.ACCESS_KEY.get_secret_value(),
                aws_secret_access_key=settings.s3.SECRET_KEY.get_secret_value(),
                region_name="us-east-1",
            ),
        )

        # Gotenberg
        state.gotenberg_client = await stack.enter_async_context(
            httpx.AsyncClient(
                base_url=str(settings.gotenberg.URL),
                timeout=settings.gotenberg.TIMEOUT,
            ),
        )

        await stack.enter_async_context(
            AsyncDeepseekClient.setup(
                settings.deepseek.API_KEY.get_secret_value(),
                str(settings.deepseek.BASE_URL),
                settings.deepseek.MODEL,
            ),
        )

        await stack.enter_async_context(
            AsyncUnsplashClient.setup(
                settings.unsplash.API_KEY.get_secret_value(),
                timeout=settings.unsplash.TIMEOUT,
            ),
        )

        yield
