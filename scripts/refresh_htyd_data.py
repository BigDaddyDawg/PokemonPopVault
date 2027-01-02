"""Build data/httyd-cards.json — How to Train Your Dragon Funko Pop catalog.

Unlike the Pokémon and Dragon Ball lines, PriceCharting has no dedicated
console for this franchise and Funko's own shop search rarely carries it any
more, so the catalogue is seeded from a curated checklist
(scripts/htyd_checklist.py) with a known-good image baked in for each entry.
Funko's shop search is still checked on top, purely to pick up a brand new
release the checklist doesn't know about yet — same "don't require a
checklist edit for a new Pop" idea as the Pokémon catalogue.
"""
from __future__ import annotations

import html as html_lib
import json
import re
import time
import urllib.request
import zlib
from datetime import datetime, timezone
from pathlib import Path

from catalog_history import carry_history, load_previous
from htyd_checklist import CHECKLIST, LINE_NAMES, LINE_ORDER

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
UA = {
    "User-Agent": (
        "PokémonPopVault/1.0 (+https://github.com/BigDaddyDawg/PokemonPopVault; "
        "fan gallery refresh)"
    )
}
BROWSER_UA = {
    **UA,
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
}
# The US and UK stores stock different Pops, so read both.
FUNKO_SEARCHES = [
    "https://funko.com/on/demandware.store/Sites-FunkoUS-Site/default/"
    "Search-UpdateGrid?q=how+to+train+your+dragon&start={start}&sz=48",
    "https://funko.com/on/demandware.store/Sites-FunkoEU-Site/en_GB/"
    "Search-UpdateGrid?q=how+to+train+your+dragon&start={start}&sz=48",
]


def clean(s: str) -> str:
    return re.sub(r"\s+", " ", html_lib.unescape(s or "")).strip()


def slugify(s: str) -> str:
    s = (s or "").lower().replace("é", "e")
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s


def fetch(url: str, headers: dict) -> str:
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=90) as resp:
        return resp.read().decode("utf-8", "ignore")


def classify_type(version: str) -> str:
    v = version.lower()
    if "18 inch" in v:
        return "Super Jumbo"
    if "10 inch" in v or "jumbo" in v or "super-sized" in v:
        return "Jumbo"
    if "deluxe" in v or "moment" in v:
        return "Pop! Moment"
    return "Pop!"


def classify_rarity(version: str, exclusive: str) -> str:
    blob = f"{version} {exclusive}".lower()
    for key, label in [
        ("flocked", "Flocked"),
        ("diamond", "Diamond"),
        ("glitter", "Pearlescent"),
        ("metallic", "Metallic"),
        ("chase", "Chase"),
    ]:
        if key in blob:
            return label
    if exclusive.strip():
        return "Exclusive"
    return "Shared"


def shop_id(pid: str) -> int:
    """Same id on every run (Python's hash() changes each time)."""
    return int(pid) if pid.isdigit() else zlib.crc32(pid.encode())


def checklist_cards() -> list[dict]:
    cards = []
    for number, name, version, line, exclusive, story, image in CHECKLIST:
        full_name = f"{name}{f' ({version})' if version else ''}"
        if number:
            full_name = f"{full_name} #{number}"
        rarity = classify_rarity(version, exclusive)
        pop_type = classify_type(version)
        key = slugify(f"{number}-{name}-{version}")
        cards.append(
            {
                "id": int(f"17{number or 0}"),
                "fullName": full_name,
                "name": name,
                "version": version or full_name,
                "rarity": rarity,
                "setCode": line,
                "setName": LINE_NAMES[line],
                "story": story,
                "type": pop_type,
                "color": exclusive or "Common retail",
                "thumb": image,
                "full": image,
                "number": number,
                "source": "checklist",
                "url": None,
                "_key": key,
            }
        )
    return cards


# Keep this to the dragon-rider cast — a plain "dragon" or "dragons" query on
# Funko's search also surfaces unrelated franchises.
HTTYD_CAST = re.compile(
    r"how to train your dragon|toothless|hiccup|astrid|stormfly|hookfang|"
    r"barf|belch|light fury|night light|gobber|snotlout|fishlegs|ruffnut|tuffnut",
    re.I,
)


def is_httyd(name: str, block: str) -> bool:
    return bool(HTTYD_CAST.search(name))


def parse_funko_tiles(html: str, keep=is_httyd) -> list[dict]:
    items = []
    for m in re.finditer(
        r'<li[^>]*class="[^"]*product[^"]*"[^>]*data-pid="(?P<pid>[^"]+)"[^>]*>(.*?)</li>',
        html,
        re.I | re.S,
    ):
        block = m.group(0)
        pid = m.group("pid")
        alts = [
            clean(a)
            for a in re.findall(r'alt="([^"]+)"', block)
            if clean(a) and clean(a).lower() not in {"product", "image"}
        ]
        name = ""
        for a in alts:
            name = re.sub(r",\s*,?\s*hi-res view.*$", "", a, flags=re.I).strip(" ,")
            if name:
                break
        href = re.search(r'href="(/[^"]+\.html)"', block)
        imgs = [
            html_lib.unescape(u)
            for u in re.findall(
                r'(https://funko\.com/dw/image/[^"\s]+\.(?:png|jpg|jpeg|webp)[^"\s]*)',
                block,
                re.I,
            )
        ]

        def score(u: str) -> int:
            sm = re.search(r"[?&]sw=(\d+)", u)
            return int(sm.group(1)) if sm else 0

        imgs = sorted(set(imgs), key=score, reverse=True)
        if not name or not imgs:
            continue
        if not re.search(r"\bpop\b", name, re.I):
            continue
        if not keep(name, block):
            continue
        thumb = imgs[0]
        full = re.sub(r"([?&]sw=)\d+", r"\g<1>800", thumb)
        full = re.sub(r"([?&]sh=)\d+", r"\g<1>800", full)
        items.append(
            {
                "pid": pid,
                "name": name,
                "url": ("https://funko.com" + href.group(1)) if href else None,
                "thumb": thumb,
                "full": full,
            }
        )
    seen = set()
    out = []
    for it in items:
        if it["pid"] in seen:
            continue
        seen.add(it["pid"])
        out.append(it)
    return out


def scrape_funko(searches=FUNKO_SEARCHES, keep=is_httyd) -> list[dict]:
    print("Scraping Funko.com search…")
    all_items: list[dict] = []
    for search in searches:
        for start in range(0, 96, 48):
            try:
                html = fetch(search.format(start=start), BROWSER_UA)
            except Exception as exc:  # noqa: BLE001
                print(f"  funko fetch failed at {start}: {exc}")
                break
            items = parse_funko_tiles(html, keep)
            print(f"  start {start}: {len(items)}")
            if not items:
                break
            all_items.extend(items)
            if len(items) < 8:
                break
            time.sleep(0.25)
    seen = set()
    out = []
    for it in all_items:
        if it["pid"] in seen:
            continue
        seen.add(it["pid"])
        out.append(it)
    print(f"  funko pops: {len(out)}")
    return out


def extract_story(name: str) -> str:
    n = name.lower()
    for story, keys in [
        ("Toothless", ("toothless",)),
        ("Light Fury", ("light fury",)),
        ("Night Lights", ("night light", "pouncer", "dart", "bam")),
        ("Hiccup", ("hiccup",)),
        ("Astrid", ("astrid",)),
        ("Stormfly", ("stormfly",)),
        ("Hookfang", ("hookfang",)),
        ("Barf and Belch", ("barf", "belch")),
        ("Gobber", ("gobber",)),
        ("Snotlout", ("snotlout",)),
        ("Fishlegs", ("fishlegs",)),
        ("Ruffnut", ("ruffnut",)),
        ("Tuffnut", ("tuffnut",)),
    ]:
        if any(k in n for k in keys):
            return story
    return "Dragon Riders"


def classify_line(name: str) -> str:
    # 2025 live-action figures carry "Live Action" or "HTTYDLA" in their copy;
    # everything else is the animated trilogy / Hidden World line.
    if re.search(r"live action", name, re.I):
        return "LIVE"
    return "ANIM"


def build_cards() -> list[dict]:
    cards = checklist_cards()
    seen_keys = {c["_key"] for c in cards}
    seen_names = {slugify(c["name"]) for c in cards}

    funko_rows = []
    try:
        funko_rows = scrape_funko()
    except Exception as exc:  # noqa: BLE001
        print(f"  funko scrape failed entirely: {exc}")

    for fr in funko_rows:
        raw = re.sub(r"^Pop!\s*", "", fr["name"], flags=re.I).strip()
        name = raw
        version = ""
        vm = re.match(r"^(.+?)\s*\((.+)\)\s*$", raw)
        if vm:
            name, version = vm.group(1).strip(), vm.group(2).strip()
        key = slugify(f"shop-{name}-{version}")
        if key in seen_keys:
            continue
        # Skip plain duplicates of a checklist name with no distinguishing version.
        if slugify(name) in seen_names and not version:
            continue
        seen_keys.add(key)
        line = classify_line(fr["name"])
        story = extract_story(name)
        cards.append(
            {
                "id": shop_id(fr["pid"]),
                "fullName": fr["name"],
                "name": name,
                "version": version or fr["name"],
                "rarity": classify_rarity(version, ""),
                "setCode": line,
                "setName": LINE_NAMES[line],
                "story": story,
                "type": classify_type(version),
                "color": "Funko Shop",
                "thumb": fr["thumb"],
                "full": fr["full"],
                "number": None,
                "source": "funko",
                "url": fr.get("url"),
            }
        )

    for c in cards:
        c.pop("_key", None)

    def sort_key(c: dict):
        line_n = LINE_ORDER.get(c.get("setCode") or "", 9)
        n = c.get("number")
        return (line_n, n is None, n or 99999, c.get("name") or "", c.get("version") or "")

    cards.sort(key=sort_key)
    return cards


def write_catalog(cards: list[dict]) -> Path:
    sets_map = {}
    for c in cards:
        code = c["setCode"]
        sets_map[code] = {
            "code": code,
            "name": c["setName"],
            "releaseDate": None,
            "type": "series",
            "number": LINE_ORDER.get(code, 9),
        }

    rarities_order = ["Shared", "Exclusive", "Chase", "Flocked", "Diamond", "Pearlescent", "Metallic"]
    present = {c["rarity"] for c in cards}
    rarities = [r for r in rarities_order if r in present] + sorted(present - set(rarities_order))

    out = {
        "generated": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "count": len(cards),
        "sets": sorted(sets_map.values(), key=lambda s: s["number"]),
        "rarities": rarities,
        "stories": sorted({c["story"] for c in cards if c["story"]}),
        "cards": cards,
        "sources": {
            "checklist": "Curated How to Train Your Dragon Funko Pop checklist",
            "funko": "Funko.com How to Train Your Dragon search",
            "images": "Funko.com + Pop figure checklist archives",
            "series": "Animated Trilogy vs. Live Action (2025)",
        },
    }
    path = DATA / "httyd-cards.json"
    carry_history(cards, load_previous(path), lambda c: c.get("rarity") or "Shared")
    path.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"Wrote {path} ({path.stat().st_size:,} bytes, {out['count']} pops)")
    return path


def main() -> None:
    DATA.mkdir(exist_ok=True)
    cards = build_cards()
    write_catalog(cards)


if __name__ == "__main__":
    main()
