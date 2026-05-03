# Anki AI Telegram bot

Telegram-бот, который через LLM создаёт колоды и карточки в [Anki](https://apps.ankiweb.net/) через [AnkiConnect](https://ankiweb.net/shared/info/2055492159).

---

## Русский

### Предварительные шаги

1. **AnkiWeb** — создайте аккаунт и войдите на [https://ankiweb.net/](https://ankiweb.net/).
2. **Anki на компьютере** — скачайте и установите Anki с официального сайта, войдите в тот же аккаунт AnkiWeb. Установите дополнение AnkiConnect: [https://ankiweb.net/shared/info/2055492159](https://ankiweb.net/shared/info/2055492159) (в Anki: «Инструменты» → «Дополнения» → вставить код `2055492159`). После установки перезапустите Anki.
3. **Telegram-бот** — в Telegram откройте [@BotFather](https://t.me/BotFather), создайте бота (`/newbot`), сохраните выданный **токен**.

### Переменные окружения

4. Скопируйте `.env.example` в `.env` и заполните:

| Переменная | Описание |
|------------|----------|
| `BOT_TOKEN` | Токен от BotFather |
| `OPENAI_KEY` | API-ключ совместимого провайдера |
| `BASE_URL` | Базовый URL API (например OpenAI или OpenRouter) |
| `ANKI_CONNECT_URL` | URL AnkiConnect. Локально: `http://127.0.0.1:8765`. **В Docker на Mac/Windows:** `http://host.docker.internal:8765` |

### Запуск Anki

5. Запустите приложение **Anki** на том же компьютере, где доступен AnkiConnect (порт по умолчанию **8765**). Дополнение AnkiConnect должно быть активно.

### Запуск агента в Docker

6. Из корня репозитория:

```bash
docker build -t anki-ai-bot .
docker run --rm -it --env-file .env anki-ai-bot
```

На Mac и Windows Docker Desktop обычно уже резолвит `host.docker.internal`. На Linux при необходимости добавьте:

```bash
docker run --rm -it --env-file .env --add-host=host.docker.internal:host-gateway anki-ai-bot
```

и в `.env` укажите `ANKI_CONNECT_URL=http://host.docker.internal:8765`.

### Запуск без Docker

```bash
cp .env.example app/.env
# отредактируйте app/.env
pip install -r requirements.txt
cd app && python main.py
```

---

## English

### Prerequisites

1. **AnkiWeb** — create an account and sign in at [https://ankiweb.net/](https://ankiweb.net/).
2. **Desktop Anki** — download and install Anki from the official site, sign in with the same AnkiWeb account. Install the **AnkiConnect** add-on: [https://ankiweb.net/shared/info/2055492159](https://ankiweb.net/shared/info/2055492159) (in Anki: *Tools* → *Add-ons* → paste code `2055492159`). Restart Anki after installation.
3. **Telegram bot** — open [@BotFather](https://t.me/BotFather) in Telegram, create a bot (`/newbot`), and save the **token**.

### Environment

4. Copy `.env.example` to `.env` and set:

| Variable | Description |
|----------|-------------|
| `BOT_TOKEN` | Token from BotFather |
| `OPENAI_KEY` | API key for your LLM provider |
| `BASE_URL` | API base URL (e.g. OpenAI or OpenRouter) |
| `ANKI_CONNECT_URL` | AnkiConnect URL. Local: `http://127.0.0.1:8765`. **In Docker on Mac/Windows:** `http://host.docker.internal:8765` |

### Run Anki

5. Start the **Anki** desktop app on the machine where AnkiConnect is available (default port **8765**). The AnkiConnect add-on must be loaded.

### Run the agent with Docker

6. From the repository root:

```bash
docker build -t anki-ai-bot .
docker run --rm -it --env-file .env anki-ai-bot
```

Ensure `.env` includes `ANKI_CONNECT_URL=http://host.docker.internal:8765` when the bot runs in a container and Anki runs on the host.

On Linux, if `host.docker.internal` is missing:

```bash
docker run --rm -it --env-file .env --add-host=host.docker.internal:host-gateway anki-ai-bot
```

### Run without Docker

```bash
cp .env.example app/.env
# edit app/.env
pip install -r requirements.txt
cd app && python main.py
```

---

## Ссылки / Links

- [AnkiWeb](https://ankiweb.net/)
- [AnkiConnect add-on (2055492159)](https://ankiweb.net/shared/info/2055492159)
