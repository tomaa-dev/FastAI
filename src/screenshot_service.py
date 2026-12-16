import logging

import httpx

from src.dependencies import state
from src.env_settings import settings

logger = logging.getLogger("uvicorn.error")


async def generate_screenshot(html_code: str) -> bytes | None:
    try:
        client = state.gotenberg_client
        files = {
            "files": ("index.html", html_code.encode("utf-8"), "text/html"),
        }
        data = {
            "width": str(settings.gotenberg.SCREENSHOT_WIDTH),
            "format": settings.gotenberg.SCREENSHOT_FORMAT,
            "waitDelay": f"{settings.gotenberg.WAIT_DELAY}s",
        }
        response = await client.post(
            "/forms/chromium/screenshot/html",
            files=files,
            data=data,
        )
        response.raise_for_status()
        return response.content
    except httpx.HTTPStatusError as e:
        logger.error(f"Ошибка Gotenberg (HTTP {e.response.status_code}): {e.response.text}")
        return None
    except Exception:
        logger.exception("Ошибка при генерации скриншота")
        return None
