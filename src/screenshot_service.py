from src.env_settings import settings


async def generate_screenshot(gotenberg_client, html_code: str) -> bytes:
    files = {
        "files": ("index.html", html_code.encode("utf-8"), "text/html"),
    }
    data = {
        "width": str(settings.gotenberg.SCREENSHOT_WIDTH),
        "format": "png",
        "waitDelay": f"{settings.gotenberg.WAIT_DELAY}s",
    }
    response = await gotenberg_client.post(
        "/forms/chromium/screenshot/html",
        files=files,
        data=data,
    )
    response.raise_for_status()
    return response.content
