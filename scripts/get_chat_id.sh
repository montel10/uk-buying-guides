#!/usr/bin/env bash
# Печатает пары «название группы → chat id» из getUpdates бота.
# Токен берётся из .env и никогда не выводится.
set -euo pipefail
cd "$(dirname "$0")/.."

if [ ! -f .env ]; then echo "Нет файла .env"; exit 1; fi
TELEGRAM_BOT_TOKEN="$(grep -E '^TELEGRAM_BOT_TOKEN=' .env | head -n1 | cut -d= -f2- | tr -d '\r" ')"
if [ -z "$TELEGRAM_BOT_TOKEN" ]; then echo "В .env пустой TELEGRAM_BOT_TOKEN"; exit 1; fi

resp="$(curl -s "https://api.telegram.org/bot${TELEGRAM_BOT_TOKEN}/getUpdates")"
if ! printf '%s' "$resp" | grep -q '"ok":true'; then
  echo "Telegram вернул ошибку: $(printf '%s' "$resp" | grep -o '"description":"[^"]*"' || echo 'нет ответа')"
  exit 1
fi

pairs="$(printf '%s' "$resp" \
  | grep -o '"chat":{"id":-[0-9]*,"title":"[^"]*"' \
  | sed -E 's/"chat":\{"id":(-[0-9]+),"title":"([^"]*)"/\2 → \1/' \
  | sort -u || true)"

if [ -z "$pairs" ]; then
  echo "Групп не найдено. Добавьте бота в группу и напишите там /start@имя_бота, затем запустите снова."
else
  printf '%s\n' "$pairs"
fi
