"""Set each Pop's price from current eBay UK listings (Browse API).

Needs EBAY_CLIENT_ID and EBAY_CLIENT_SECRET (a Production keyset from
developer.ebay.com). Without them it does nothing, so the refresh still runs.

    python scripts/refresh_ebay_prices.py              # Pokémon and Dragon Ball
    python scripts/refresh_ebay_prices.py cards.json   # one catalogue
"""
from __future__ import annotations

import base64
import json
import os
import re
import statistics
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
CATALOGUES = ["cards.json", "dbz-cards.json", "httyd-cards.json", "dw-cards.json"]
TOKEN_URL = "https://api.ebay.com/identity/v1/oauth2/token"
SEARCH_URL = "https://api.ebay.com/buy/browse/v1/item_summary/search"
SCOPE = "https://api.ebay.com/oauth/api_scope"
MARKETPLACE = "EBAY_GB"
# Fewer than this many matching listings is too thin to call a price.
MIN_LISTINGS = 3

# Words that mean the listing is not one boxed Pop.
JUNK = re.compile(
    r"\b(lot|lots|bundle|job ?lot|set of|x ?[2-9]|[2-9] ?x|custom|empty box|box only|"
    r"no box|unboxed|out of box|oob|protector|case|keychain|keyring|bitty|mini|"
    r"pocket|choose|pick|select|you choose|damaged|read|sticker only|proxy|fake|replica)\b",
    re.I,
)
# Finishes that make a Pop a different item from the plain one.
FINISHES = {
    "Flocked": r"flock",
    "Diamond": r"diamond|glitter",
    "Pearlescent": r"pearl",
    "Soft Color": r"soft colou?r",
    "Metallic": r"metallic",
    "Jumbo": r"jumbo|10 ?(?:\"|inch|in\b)|25 ?cm",
    "Super Jumbo": r"18 ?(?:\"|inch|in\b)|super ?sized",
    "Glow": r"\bglow|gitd\b",
    "Chase": r"\bchase\b",
}


def get_token(client_id: str, secret: str) -> str:
    auth = base64.b64encode(f"{client_id}:{secret}".encode()).decode()
    body = urllib.parse.urlencode({"grant_type": "client_credentials", "scope": SCOPE}).encode()
    req = urllib.request.Request(
        TOKEN_URL,
        data=body,
        headers={
            "Authorization": f"Basic {auth}",
            "Content-Type": "application/x-www-form-urlencoded",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)["access_token"]


def search(token: str, query: str) -> list[dict]:
    params = urllib.parse.urlencode(
        {
            "q": query,
            "limit": "100",
            "filter": "buyingOptions:{FIXED_PRICE},conditions:{NEW},priceCurrency:GBP",
        }
    )
    req = urllib.request.Request(
        f"{SEARCH_URL}?{params}",
        headers={
            "Authorization": f"Bearer {token}",
            "X-EBAY-C-MARKETPLACE-ID": MARKETPLACE,
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp).get("itemSummaries") or []


def card_finishes(card: dict) -> set[str]:
    blob = f"{card.get('type', '')} {card.get('rarity', '')} {card.get('version', '')} {card.get('fullName', '')}"
    found = {f for f, pat in FINISHES.items() if re.search(pat, blob, re.I)}
    if "Super Jumbo" in found:
        found.discard("Jumbo")
    return found


def clean_name(card: dict) -> str:
    name = re.sub(r"^Pop!\s*", "", card.get("name") or "", flags=re.I)
    name = re.sub(r"^(Jumbo|Premium)\s+", "", name, flags=re.I)
    return name.strip()


def query_for(card: dict) -> str:
    parts = ["funko pop", clean_name(card)]
    version = card.get("version") or ""
    if version and version != card.get("fullName"):
        # Keep pose words such as "Sitting", drop retailer names.
        words = re.sub(r"\b(10|18) inch\b|exclusive|collection|SE\b", "", version, flags=re.I)
        parts.append(words.strip())
    if card.get("number"):
        parts.append(str(card["number"]))
    for finish in card_finishes(card):
        if finish not in " ".join(parts):
            parts.append(finish.lower())
    return re.sub(r"\s+", " ", " ".join(parts)).strip()


def listing_matches(title: str, card: dict) -> bool:
    t = title.lower()
    if "funko" not in t or JUNK.search(t):
        return False
    for word in re.findall(r"[a-z0-9]+", clean_name(card).lower()):
        if len(word) > 1 and word not in t:
            return False
    number = card.get("number")
    other_numbers = {int(n) for n in re.findall(r"#\s*(\d{2,4})\b", t)}
    if number and other_numbers and number not in other_numbers:
        return False
    want = card_finishes(card)
    for finish, pat in FINISHES.items():
        has = bool(re.search(pat, t, re.I))
        if finish in want and not has:
            return False
        if finish not in want and has:
            return False
    return True


def price_for(token: str, card: dict) -> tuple[float, int] | None:
    items = search(token, query_for(card))
    prices = []
    for it in items:
        if not listing_matches(it.get("title") or "", card):
            continue
        price = it.get("price") or {}
        if price.get("currency") != "GBP":
            continue
        try:
            prices.append(float(price["value"]))
        except (KeyError, ValueError):
            continue
    if len(prices) < MIN_LISTINGS:
        return None
    # The median ignores the odd silly listing at either end.
    return round(statistics.median(prices), 2), len(prices)


def update(path: Path, token: str) -> None:
    catalog = json.loads(path.read_text(encoding="utf-8"))
    cards = catalog.get("cards") or []
    priced = 0
    for i, card in enumerate(cards):
        try:
            result = price_for(token, card)
        except urllib.error.HTTPError as exc:
            if exc.code == 429:
                print("::warning::eBay daily call limit reached; keeping the rest as they were")
                break
            print(f"  {card.get('fullName')}: eBay error {exc.code}")
            continue
        except Exception as exc:  # noqa: BLE001
            print(f"  {card.get('fullName')}: {exc}")
            continue
        if result:
            card["priceGbp"], card["priceListings"] = result
            card["priceSource"] = "ebay"
            card.pop("priceUsd", None)
            priced += 1
        time.sleep(0.2)
        if (i + 1) % 50 == 0:
            print(f"  {i + 1}/{len(cards)} checked, {priced} priced")
    catalog["priceGenerated"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    catalog.setdefault("sources", {})["prices"] = "eBay UK listings (median asking price, new)"
    path.write_text(json.dumps(catalog, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"{path.name}: {priced}/{len(cards)} Pops priced from eBay")


def main() -> None:
    client_id = os.environ.get("EBAY_CLIENT_ID", "").strip()
    secret = os.environ.get("EBAY_CLIENT_SECRET", "").strip()
    if not client_id or not secret:
        print("::warning::EBAY_CLIENT_ID / EBAY_CLIENT_SECRET not set; skipping eBay prices")
        return
    token = get_token(client_id, secret)
    for name in sys.argv[1:] or CATALOGUES:
        path = DATA / name
        if path.exists():
            update(path, token)


if __name__ == "__main__":
    main()
