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


## Настройка переменных окружения
Для работы приложения создайте файл `.env` в корне проекта на основе `.env.example` (или запросите значения у тимлида). 
В нём должны быть указаны:
- `DEEPSEEK_API_KEY` — ключ для доступа к нейросети.
- `DEEPSEEK_BASE_URL` — адрес API (например, `https://api.vsegpt.ru/v1`).
- `DEEPSEEK_MODEL` — название модели.
- `UNSPLASH_API_KEY` — ключ для поиска картинок.


Сервер будет доступен по адресу: http://127.0.0.1:8000/