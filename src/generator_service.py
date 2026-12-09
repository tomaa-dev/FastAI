from html_page_generator import (
    AsyncDeepseekClient, 
    AsyncUnsplashClient,
    AsyncPageGenerator,
)
from src.env_settings import settings


async def generate_html(prompt: str):
    async with (
        AsyncUnsplashClient.setup(
            settings.UNSPLASH_API_KEY.get_secret_value(),
            timeout=settings.UNSPLASH_TIMEOUT,
        ),
        AsyncDeepseekClient.setup(
            settings.DEEPSEEK_API_KEY.get_secret_value(),
            settings.DEEPSEEK_BASE_URL,
            settings.DEEPSEEK_MODEL,
        ),
    ):
        generator = AsyncPageGenerator(debug_mode=settings.DEBUG)

        full_html = ""
        async for chunk in generator(prompt):
            if isinstance(chunk, list):
                full_html += "".join(str(item) for item in chunk)
            else:
                full_html += str(chunk)

        if not full_html.strip():
            full_html = generator.html_page.html_code

        if "<!DOCTYPE html>" in full_html:
            full_html = full_html.split("<!DOCTYPE html>", 1)[1]
            full_html = "<!DOCTYPE html>" + full_html
        elif "<html" in full_html:
            full_html = full_html.split("<html", 1)[1]
            full_html = "<html" + full_html

        return full_html.strip()
