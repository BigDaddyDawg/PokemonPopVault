"""Build data/dw-coming-soon.json from Funko's shop and blog."""
from __future__ import annotations

import json
import re
from datetime import datetime, timezone

from refresh_dw_data import is_doctor_who
from refresh_htyd_coming_soon import (
    BROWSER_UA,
    DATA,
    FUNKO_NEWS,
    FUNKO_SEARCH,
    JINA_NEWS,
    UA,
    fetch,
    parse_funko_preorders,
    parse_news_markdown,
)

SHOP = "https://funko.com/gb/search?q=doctor+who"
KEYWORDS = re.compile(r"doctor who|dalek|tardis|cyberm[ae]n|funko", re.I)


def main() -> None:
    path = DATA / "dw-coming-soon.json"
    previous = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}

    try:
        html = fetch(FUNKO_SEARCH.replace("how+to+train+your+dragon", "doctor+who"), BROWSER_UA)
        reveals = parse_funko_preorders(html, is_doctor_who)
        reveals = [r for r in reveals if r["isExternalReveal"]] or reveals[:12]
    except Exception as exc:  # noqa: BLE001
        print(f"  shop fetch failed, keeping the last list: {exc}")
        reveals = previous.get("reveals") or []
    print(f"  shop reveals: {len(reveals)}")

    try:
        news = parse_news_markdown(
            fetch(JINA_NEWS, {**UA, "Accept": "text/html", "X-Return-Format": "html"}), KEYWORDS
        )
    except Exception as exc:  # noqa: BLE001
        print(f"  news failed, keeping the last list: {exc}")
        news = previous.get("news") or []

    gallery = [r["full"] for r in reveals][:6]
    out = {
        "generated": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "sources": {"catalog": "Funko.com Doctor Who search", "news": FUNKO_NEWS, "shop": SHOP},
        "upcomingSets": [
            {
                "code": "S5",
                "name": "Doctor Who: 2026 Wave",
                "releaseDate": None,
                "type": "wave",
                "number": 1,
                "blurb": (
                    "Funko's return to Doctor Who: the Ninth, Tenth, Eleventh and Fifteenth "
                    "Doctors, River Song, a Bronze Dalek and a Deluxe TARDIS."
                ),
                "productUrl": SHOP,
                "gallery": gallery,
                "heroImage": gallery[0] if gallery else None,
                "revealedCount": len(gallery),
                "hasAllCards": False,
            }
        ],
        "reveals": reveals,
        "news": news,
    }
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Wrote {path}")


if __name__ == "__main__":
    main()
