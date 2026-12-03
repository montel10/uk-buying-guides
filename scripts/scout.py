#!/usr/bin/env python3
"""Weekly scout agent: searches what is in demand (online course topics, developer tools, digital products)
and sends 3-5 sourced ideas to Telegram. It only reports: it never builds or sells anything by itself.
Cost: 4 Tavily searches + 1 Gemini call per week. Env: GEMINI_API_KEY, TAVILY_API_KEY, TELEGRAM_*."""
import html
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from agent import TODAY, AgentError, gemini, source_pack, tavily, telegram  # noqa: E402

QUERIES = [
    "most in-demand online course topics 2026",
    "fastest growing developer tools and programming skills 2026",
    "best selling digital products for solo creators 2026",
    "small software tools people pay for 2026 trends",
]


def main():
    seen, sources = set(), []
    for q in QUERIES:
        for r in tavily(q, n=4):
            if r["url"] not in seen and len(sources) < 12:
                seen.add(r["url"])
                sources.append({**r, "text": r["text"][:2500]})
    if len(sources) < 4:
        raise AgentError(f"поиск нашёл только {len(sources)} источника(ов)")

    text, model = gemini(f"""Today is {TODAY}. You are a market scout for a solo creator with zero budget who can make
online courses or small software tools with AI help. From the numbered SOURCES only, pick 3-5 concrete product ideas
that show real current demand. For each idea write in Russian, plain text (no markdown, no HTML):
<number>. <idea name>
Спрос: what in the sources shows demand, with source numbers like [2]
Конкуренция: what the sources say about competition, or "в источниках нет данных"
Риски: honest risks (quality, legal, saturation)
Трудозатраты: low/medium/high and why
Do not invent numbers, prices or trends that are not in the sources. If the evidence is weak, say so.

SOURCES:
{source_pack(sources)}""", max_tokens=4096)

    links = "\n".join(f'[{i}] <a href="{html.escape(s["url"])}">{html.escape(s["title"][:70])}</a>'
                      for i, s in enumerate(sources, 1))
    # two messages: Telegram limit is 4096 chars and a cut in the middle of an HTML tag is rejected
    telegram(f"🔭 <b>Разведка спроса {TODAY}</b>\n{html.escape(text.strip()[:3500])}")
    telegram(f"📎 Источники:\n{links}\n\n🙋 Это только идеи. Ничего не создаётся и не продаётся без вашего решения.")


if __name__ == "__main__":
    try:
        main()
    except Exception as ex:
        print("ERROR:", type(ex).__name__, " ".join(str(ex).split())[:300])
        telegram(f"⚠️ <b>Разведка {TODAY}</b> не удалась: {html.escape(' '.join(str(ex).split())[:300])}")
        sys.exit(1)
