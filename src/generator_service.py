import asyncio
import logging
import re
from pathlib import Path

from html_page_generator import AsyncPageGenerator

from src.env_settings import settings
from src.s3_service import upload_html_to_s3, upload_screenshot_to_s3
from src.screenshot_service import generate_screenshot

logger = logging.getLogger(__name__)


SIZE_LIMIT = (
    " Сделай сайт компактным: весь код не длиннее 100 строк, "
    "не больше 4 секций, CSS короткий, без комментариев. "
    "Обязательно закончи страницу тегами </body></html>."
)

HTML_CLOSING_TAG = "</html>"
HTML_CLOSING_TAG_LENGTH = len(HTML_CLOSING_TAG)


_background_tasks: set[asyncio.Task] = set()


def _chunk_to_text(chunk) -> str:
    if isinstance(chunk, list):
        return "".join(str(item) for item in chunk)
    return str(chunk)


def _first_page(text: str) -> str:
    end = text.lower().find(HTML_CLOSING_TAG)
    if end == -1:
        return ""
    return text[: end + HTML_CLOSING_TAG_LENGTH]


async def _stream_html(
    generator,
    prompt: str,
    queue: asyncio.Queue,
    streamed_parts: list[str],
) -> str:
    started = False
    buffer = ""
    full_prompt = f"{prompt}{SIZE_LIMIT}"
    async for chunk in generator(full_prompt):
        text = _chunk_to_text(chunk)
        if not started:
            buffer += text
            match = re.search(r"<!doctype|<html", buffer, re.IGNORECASE)
            if not match:
                continue
            started = True
            text = buffer[match.start():]
        streamed_parts.append(text)
        await queue.put(text)
    return generator.html_page.html_code


def _log_html_info(html_code: str) -> None:
    logger.info(f"Длина HTML: {len(html_code)}")
    logger.info(f"Конец HTML: {html_code[-100:]}")
    if HTML_CLOSING_TAG not in html_code.lower():
        logger.warning("HTML оборван: нет закрывающего </html>")


async def _save_site(s3_client, gotenberg_client, html_code: str):
    Path("index.html").write_text(html_code, encoding="utf-8")
    url = await upload_html_to_s3(s3_client, html_code)
    logger.info(f"HTML загружен в S3: {url}")

    screenshot_bytes = await generate_screenshot(gotenberg_client, html_code)
    screenshot_url = await upload_screenshot_to_s3(s3_client, screenshot_bytes, "index.png")
    logger.info(f"Скриншот загружен в S3: {screenshot_url}")


async def generate_to_queue(prompt: str, queue: asyncio.Queue, s3_client, gotenberg_client):
    streamed_parts: list[str] = []
    html_code = None
    try:
        generator = AsyncPageGenerator(debug_mode=settings.DEBUG)
        html_code = await _stream_html(generator, prompt, queue, streamed_parts)
        _log_html_info(html_code)
    except Exception:
        logger.exception("Ошибка генерации сайта")
        html_code = _first_page("".join(streamed_parts))
        if html_code:
            logger.warning("Сохранена первая готовая страница (генерация оборвалась)")
    finally:
        if html_code:
            try:
                await _save_site(s3_client, gotenberg_client, html_code)
            except Exception:
                logger.exception("Не удалось сохранить сайт")
        await queue.put(None)


async def generate_html_stream(prompt: str, s3_client, gotenberg_client):
    queue: asyncio.Queue = asyncio.Queue()
    task = asyncio.create_task(
        generate_to_queue(prompt, queue, s3_client, gotenberg_client),
    )
    _background_tasks.add(task)
    task.add_done_callback(_background_tasks.discard)

    while True:
        text = await queue.get()
        if text is None:
            break
        yield text
