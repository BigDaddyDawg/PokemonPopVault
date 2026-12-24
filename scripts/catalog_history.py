"""Carry each Pop's history across refreshes: when it was first listed, and its id."""
from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable


def load_previous(path: Path) -> list[dict]:
    if not path.exists():
        return []
    return json.loads(path.read_text(encoding="utf-8")).get("cards") or []


def _slug(s: str) -> str:
    s = re.sub(r"^pop!\s*", "", (s or "").lower())
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def carry_history(
    cards: list[dict], previous: list[dict], finish: Callable[[dict], str]
) -> None:
    """Stamp new Pops with today's date, keep the date for known ones.

    When a shop listing is replaced by the numbered PriceCharting entry for the
    same Pop, the new entry takes over the old id, so owned and wishlist marks
    (stored by id) stay put and it does not count as newly listed again.
    """
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    by_id = {c["id"]: c for c in previous}
    current = {c["id"] for c in cards}
    gone_shop = {
        (_slug(c.get("name") or ""), finish(c)): c
        for c in previous
        if c.get("source") == "funko" and c["id"] not in current
    }
    for c in cards:
        old = by_id.get(c["id"])
        if old is None:
            old = gone_shop.pop((_slug(c.get("name") or ""), finish(c)), None)
            if old is not None:
                print(f"  {c['fullName']} keeps the id of shop listing {old['fullName']}")
                c["id"] = old["id"]
        if old is None:
            c["firstListed"] = today
        elif old.get("firstListed"):
            c["firstListed"] = old["firstListed"]
