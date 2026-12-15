import logging

import httpx

from src.env_settings import settings

logger = logging.getLogger("uvicorn.error")


async def generate_screenshot(html_code: str) -> bytes | None:
    try:
        async with httpx.AsyncClient(
            base_url=str(settings.gotenberg.URL),
            timeout=settings.gotenberg.TIMEOUT,
        ) as client:
            files = {
                "files": ("index.html", html_code.encode("utf-8"), "text/html"),
            }
            data = {
                "width": str(settings.gotenberg.SCREENSHOT_WIDTH),
                "format": settings.gotenberg.SCREENSHOT_FORMAT,
                "waitDelay": "5s",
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
