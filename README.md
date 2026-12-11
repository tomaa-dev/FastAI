# FastAI

Backend-приложение FastAI.


## Требования
- Python 3.13 (управляется через `uv`)
- Git
- Make (для Windows: установить через ezwinports)


## Локальная установка на Windows
1. Склонируйте репозиторий:
`git clone https://github.com/tomaa-dev/FastAI.git`
2. Перейдите в папку проекта:
`cd FastAI`
3. Установите зависимости и создайте виртуальное окружение:
`uv sync`
4. Активируйте окружение (в Git Bash):
`source .venv/Scripts/activate`
5. Запустите сервер для разработки:
`fastapi dev src/main.py`
(или PYTHONIOENCODING=utf-8 NO_PROXY="*" uvicorn src.main:app --reload)


## Настройка переменных окружения
Для работы приложения создайте файл `.env` в корне проекта на основе `.env.example` (или запросите значения у тимлида). 
В нём должны быть указаны:

`DEEPSEEK_API_KEY` — ключ для доступа к нейросети.
`DEEPSEEK_BASE_URL` — адрес API (например, `https://api.vsegpt.ru/v1`).
`DEEPSEEK_MODEL` — название модели.
`UNSPLASH_API_KEY` — ключ для поиска картинок.


## Настройка S3 (MinIO)
Для хранения сгенерированных файлов используется S3-совместимое хранилище (MinIO).

В файле `.env` необходимо указать групповые настройки:

`S3_ENDPOINT_URL` — адрес API MinIO (например, `http://127.0.0.1:9000`).
`S3_ACCESS_KEY` — логин для доступа к MinIO (по умолчанию `minioadmin`).
`S3_SECRET_KEY` — пароль для доступа к MinIO (по умолчанию `minioadmin`).
`S3_BUCKET_NAME` — имя бакета (например, `fastai-sites`).
`S3_TIMEOUT` — таймаут подключения (в секундах).
`S3_MAX_CONNECTIONS` — лимит одновременных подключений.

**Обязательные настройки:** `S3_ENDPOINT_URL`, `S3_ACCESS_KEY`, `S3_SECRET_KEY`, `S3_BUCKET_NAME`.


## Настройка Gotenberg (генерация скриншотов)
Для создания скриншотов сгенерированных сайтов используется сервис Gotenberg.

В файле `.env` необходимо указать групповые настройки:

`GOTENBERG_URL` — адрес API Gotenberg (например, `https://demo.gotenberg.dev`).
`GOTENBERG_SCREENSHOT_WIDTH` — ширина скриншота в пикселях (например, `1280`).
`GOTENBERG_SCREENSHOT_FORMAT` — формат изображения (png).
`GOTENBERG_MAX_CONNECTIONS` — лимит одновременных подключений.
`GOTENBERG_TIMEOUT` — таймаут генерации скриншота (в секундах).
`GOTENBERG_WAIT_DELAY` — время ожидания завершения анимаций на странице (в секундах).

Сервер будет доступен по адресу: http://127.0.0.1:8000/