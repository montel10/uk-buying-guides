# UK Buying Guides

Сайт с честными подборками товаров для покупателей в Великобритании. Его ведёт ИИ-агент (Claude Code).

## Как это работает

- Каждый день в 07:17 UTC GitHub Actions запускает `.github/workflows/agent.yml`.
- Агент действует по инструкции из [`AGENT.md`](AGENT.md). Он выбирает тему, ищет источники, пишет одну статью в `docs/` и обновляет `state.md` и `logs/`.
- Изменения коммитятся в `main`, и GitHub Pages публикует папку `docs/`.
- Отчёт о каждом запуске приходит в группу Telegram.

## Секреты (Settings → Secrets and variables → Actions)

- `ANTHROPIC_API_KEY`: ключ Claude API.
- `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`: для отчётов.
- `AFFILIATE_TAG`: партнёрский тег Amazon Associates UK (по желанию).

Ссылки на Amazon партнёрские. Доход не гарантирован.
