# Разработчикам бэкенда

[TOC]

## Как развернуть локально

### Необходимое ПО

Для запуска ПО вам понадобятся консольный Git и Make. Инструкции по их установке ищите на
официальных сайтах:

- [Git SCM](https://git-scm.com/)
- [GNU Make](https://www.gnu.org/software/make/)

Вы можете проверить, установлены ли эти программы с помощью команд:
```shell
$ git --version
git version 2.37.1.windows.1

$ make --version
GNU Make 4.4.1
Built for Windows32
<...>
```

Для тех, кто использует Windows необходимы также программы **git** и **git bash**. В **git bash** необходимо дополнительно установить
**make**:

- Перейдите на сайт [ezwinports](https://sourceforge.net/projects/ezwinports/files/)
- Скачайте `make-4.4.1-without-guile-w32-bin.zip` (выберите версию без `guile`)
- Извлеките архив
- Скопируйте содержимое архива в `C:\ProgramFiles\Git\mingw64\` **БЕЗ** перезаписи/замены любых вложенных файлов.

Все дальнейшие команды запускать из-под **git bash**.

### Создание виртуального окружения для работы с IDE

IDE для корректной работы подсказок необходимо развернуть виртуальное окружение со всеми установленными зависимостями.

В качестве пакетного менеджера на проекта используется [uv](https://docs.astral.sh/uv/).

[Установите uv](https://gitlab.dvmn.org/root/fastapi-articles/-/wikis/Uv-package-manager#1-%D1%83%D1%81%D1%82%D0%B0%D0%BD%D0%BE%D0%B2%D0%BA%D0%B0-uv) и в корне репозитория выполните команду

```shell
$ uv sync
```

[uv](https://docs.astral.sh/uv/) создаст виртуальное окружение, установит необходимую версию Python и все необходимые зависимости.

После этого активируйте виртуальное окружение в текущей сессии терминала:

```shell
$ source .venv/bin/activate  # для Linux
$ .\.venv\Scripts\activate  # Для Windows
```

### Настройка pre-commit хуков

В репозитории используются хуки [pre-commit](https://pre-commit.com/), чтобы автоматически запускать линтеры и автотесты.

В корне репозитория в **активированном виртуальном окружении** запустите команду для настройки хуков:

```shell
$ pre-commit install
pre-commit installed at .git/hooks/pre-commit
```

В последующем при коммите автоматически будут запускаться линтеры и другие проверки. Если проверки не пройдут, то коммит прервётся с ошибкой.

Если вам потребуется сделать коммит без проверок, то вы можете отключить их с помощью флага `--no-verify`:
```shell
git commit -m 'Message' --no-verify
```

## Как вести разработку

Код проекта находится в папке `/src`.

Находясь в корневой директории проекта, запустить проект можно командой:

```shell
$ fastapi dev src/main.py
```
если возникают проблемы с кодировкой/прокси:

```shell
$ PYTHONIOENCODING=utf-8 NO_PROXY="*" uvicorn src.main:app --reload
```

Проект будет работать по адресу http://127.0.0.1:8000/

### Как установить python-пакет в виртуальное окружение

В качестве менеджера пакетов используется [uv](https://docs.astral.sh/uv/).

Вот пример как добавить в зависимости библиотеку `beautifulsoup4`.

```shell
$ uv add beautifulsoup4
```

Конфигурационные файлы `pyproject.toml` и `uv.lock` обновятся автоматически.

Аналогичным образом можно удалять python-пакеты:

```shell
$ uv remove beautifulsoup4
```

Если необходимо обновить `uv.lock` вручную, то используйте команду:

```shell
$ uv lock
```

### Команды для быстрого запуска с помощью make

Для вывода списка часто используемых коротких команд используйте команду

```shell
$ make list
...
```

## Схемы приложения

Для понимания архитектуры проекта ознакомьтесь со схемами:
- [Схема локальной инсталляции бэкенда](https://dvmn.org/media/filer_public/15/32/1532e61b-c7dc-4338-af61-e3ce9df42686/backend_local_installationdrawio.png)
- [Схема Prod-инсталляции бэкенда](https://dvmn.org/media/filer_public/91/78/9178f016-77d6-4d69-bc85-d1012b374773/backend_prod_installationdrawio.png)
- [Схема декомпозиции бэкенда по подсистемам](https://dvmn.org/media/filer_public/2c/03/2c038f84-84fb-4dd0-b69b-d685620aafa8/backend_decompositiondrawio.png)

## Проверка и форматирование кода

Проект использует линтер `Ruff` для проверки и форматирования кода.

- Проверить код на наличие ошибок:

```shell
$ make lint
```

## Запуск MinIO локально

Для работы с файлами (S3) используется MinIO. 
1. Скачайте `minio.exe` и положите его в папку `C:\minio`.
2. Запустите сервер:

```powershell
cd C:\minio
.\minio.exe server C:\minio\data --console-address :9001 --license C:\minio\minio.license
```
3. Откройте веб-интерфейс: http://127.0.0.1:9001
4. Войдите с логином и паролем.

## Запуск Gotenberg локально

Для генерации скриншотов сайтов используется сервис Gotenberg.

1. Скачайте `gotenberg.exe` для Windows со страницы [релизов Gotenberg](https://github.com/gotenberg/gotenberg/releases).
2. Положите его в папку `C:\gotenberg`.
3. Запустите сервер:

```powershell
cd C:\gotenberg
.\gotenberg.exe --api-port 3000
```

4.В файле .env укажите публичное Demo API:

```
GOTENBERG_URL=https://demo.gotenberg.dev
```

