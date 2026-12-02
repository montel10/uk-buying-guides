#!/usr/bin/env python3
"""Weekly controller agent: checks the live site and recent agent runs without using any AI quota,
then sends a Telegram report. Env: TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID."""
import datetime as dt
import html
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from agent import ROOT, SITE_URL, STATE_JSON, telegram  # noqa: E402

UA = {"User-Agent": "Mozilla/5.0 (compatible; uk-buying-guides-check)"}


def status(url):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=20) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code
    except Exception as e:
        return type(e).__name__


def main():
    today = dt.datetime.now(dt.timezone.utc).date()
    state = json.loads(STATE_JSON.read_text(encoding="utf-8")) if STATE_JSON.exists() else {"articles": []}
    arts = state["articles"]
    week = [a for a in arts if (today - dt.date.fromisoformat(a["date"])).days < 7]
    logs = sorted((ROOT / "logs").glob("*.md")) if (ROOT / "logs").exists() else []
    last_log = logs[-1].stem if logs else "нет"

    problems = []
    pages = ["index.html", "about.html", "disclosure.html", "sitemap.xml"] + [a["slug"] + ".html" for a in arts]
    for p in pages:
        s = status(f"{SITE_URL}/{p}")
        if s != 200:
            problems.append(f"{p}: {s}")
    # sources cited in this week's articles: dead links hurt trust
    dead = 0
    for a in week:
        page = (ROOT / "docs" / f"{a['slug']}.html").read_text(encoding="utf-8")
        for u in re.findall(r'id="src-\d+"><a href="([^"]+)"', page):
            if status(html.unescape(u)) not in (200, 401, 403, 429):  # 401/403/429: site blocks bots, page likely fine
                dead += 1
    if dead:
        problems.append(f"битых ссылок на источники за неделю: {dead}")
    if len(week) < 5:
        problems.append(f"за неделю опубликовано {len(week)} из 7 — смотри ⚠️-отчёты и Actions")

    telegram(f"""🛡 <b>Недельная проверка {today}</b>
🌐 Страниц проверено: {len(pages)}
📚 Статей всего: {len(arts)}, за 7 дней: {len(week)}
🗒 Последний лог: {last_log}
{'✅ Проблем не найдено' if not problems else '⚠️ ' + html.escape('; '.join(problems[:15]))}""")


if __name__ == "__main__":
    main()
