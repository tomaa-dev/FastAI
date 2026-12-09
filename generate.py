import asyncio
import os
from dotenv import load_dotenv
from html_page_generator import (
    AsyncDeepseekClient, 
    AsyncUnsplashClient,
    AsyncPageGenerator,
)
import sys

sys.stdout.reconfigure(encoding="utf-8")

load_dotenv()

async def main():
    deepseek_key = os.getenv("DEEPSEEK_API_KEY")
    base_url = os.getenv("DEEPSEEK_BASE_URL")
    model = os.getenv("DEEPSEEK_MODEL")
    unsplash_key = os.getenv("UNSPLASH_CLIENT_ID")
    
    async with (
        AsyncUnsplashClient.setup(unsplash_key, timeout=10),
        AsyncDeepseekClient.setup(deepseek_key, base_url, model),
    ):
        generator = AsyncPageGenerator(debug_mode=True)
        prompt = ("Создай красивый лендинг для кофейни с заголовком 'Лучший кофе'. "
          "Сделай компактно: 3 секции (hero, меню из 3 карточек, контакты), "
          "короткий CSS без лишних эффектов, весь код не длиннее 250 строк.")

        async for chunk in generator(prompt):
            print(chunk, end="", flush=True)

        with open("generated_site.html", "w", encoding="utf-8") as f:
            f.write(generator.html_page.html_code)


if __name__ == "__main__":
    asyncio.run(main())