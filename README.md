# UK Buying Guides

Сайт с честными подборками товаров для покупателей в Великобритании. Его ведёт ИИ-агент (Claude Code).

## Как это работает

- Каждый день в 07:17 UTC GitHub Actions запускает `.github/workflows/agent.yml`.
- Агент — это скрипт [`scripts/agent.py`](scripts/agent.py) на бесплатном уровне Google Gemini с поиском Google. Правила честности взяты из [`AGENT.md`](AGENT.md). Скрипт выбирает тему, ищет источники, пишет одну статью в `docs/` и обновляет `state.md`, `state.json` и `logs/`.
- Список источников берётся только из реальных результатов поиска. Если источников нет, статья не публикуется.
- Ссылки на Amazon делаются ссылками на поиск amazon.co.uk, поэтому ИИ не выдумывает адреса товаров.
- Изменения коммитятся в `main`, и GitHub Pages публикует папку `docs/`.
- Отчёт о каждом запуске приходит в группу Telegram.

## Секреты (Settings → Secrets and variables → Actions)

- `GEMINI_API_KEY`: бесплатный ключ из aistudio.google.com.
- `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`: для отчётов.
- `AFFILIATE_TAG`: партнёрский тег Amazon Associates UK (по желанию).

Ссылки на Amazon партнёрские. Доход не гарантирован.
