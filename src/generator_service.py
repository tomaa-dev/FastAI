import asyncio
import logging
import re
from pathlib import Path
from html_page_generator import (
    AsyncDeepseekClient, 
    AsyncUnsplashClient,
    AsyncPageGenerator,
)
from src.env_settings import settings
from src.s3_service import upload_html_to_s3
from src.screenshot_service import generate_screenshot
from src.s3_service import upload_html_to_s3, upload_screenshot_to_s3


logger = logging.getLogger("uvicorn.error")

SIZE_LIMIT = (
    " Сделай сайт компактным: весь код не длиннее 100 строк, "
    "не больше 4 секций, CSS короткий, без комментариев. "
    "Обязательно закончи страницу тегами </body></html>."
)

_background_tasks: set[asyncio.Task] = set()


def _chunk_to_text(chunk) -> str:
    if isinstance(chunk, list):
        return "".join(str(item) for item in chunk)
    return str(chunk)


def _first_page(text: str) -> str:
    end = text.lower().find("</html>")
    return text[: end + 7] if end != -1 else ""


async def _save_site(html_code: str):
    Path("index.html").write_text(html_code, encoding="utf-8")
    try:
        url = await upload_html_to_s3(html_code)
        logger.info(f"HTML загружен в S3: {url}")

        screenshot_bytes = await generate_screenshot(html_code)
        if screenshot_bytes:
            screenshot_url = await upload_screenshot_to_s3(screenshot_bytes, "index.png")
            logger.info(f"Скриншот загружен в S3: {screenshot_url}")
        else:
            logger.warning("Не удалось сгенерировать скриншот")

    except Exception:
        logger.exception("Не удалось загрузить HTML в S3")


async def generate_to_queue(prompt: str, queue: asyncio.Queue):
    streamed = ""
    try:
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

            started = False
            buffer = ""
            async for chunk in generator(prompt + SIZE_LIMIT):
                text = _chunk_to_text(chunk)
                if not started:
                    buffer += text
                    match = re.search(r"<!doctype|<html", buffer, re.IGNORECASE)
                    if not match:
                        continue
                    started = True
                    text = buffer[match.start():]
                streamed += text
                await queue.put(text)

            html_code = generator.html_page.html_code
            logger.info(f"Длина HTML: {len(html_code)}")
            logger.info(f"Конец HTML: {html_code[-100:]}")

        await _save_site(html_code)
        if "</html>" not in html_code.lower():
            logger.warning("HTML оборван: нет закрывающего </html>")
    except Exception:
        logger.exception("Ошибка генерации сайта")
        html_code = _first_page(streamed)
        if html_code:
            await _save_site(html_code)
            logger.warning("Сохранена первая готовая страница (генерация оборвалась)")
    finally:
        await queue.put(None)


async def generate_html_stream(prompt: str):
    queue: asyncio.Queue = asyncio.Queue()
    task = asyncio.create_task(generate_to_queue(prompt, queue))
    _background_tasks.add(task)
    task.add_done_callback(_background_tasks.discard)

    while True:
        text = await queue.get()
        if text is None:
            break
        yield text
