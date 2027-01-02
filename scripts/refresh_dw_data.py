"""Build data/dw-cards.json — Doctor Who Funko Pop catalogue.

Seeded from scripts/dw_checklist.py, plus anything new in Funko's shop search.
Shares its Funko scraping with the How to Train Your Dragon refresh.
"""
from __future__ import annotations

import json
import re
from datetime import datetime, timezone

from catalog_history import carry_history, load_previous
from dw_checklist import CHECKLIST, LINE_NAMES, LINE_ORDER
from refresh_htyd_data import DATA, FUNKO_SEARCHES, scrape_funko, shop_id

SEARCHES = [s.replace("how+to+train+your+dragon", "doctor+who") for s in FUNKO_SEARCHES]
DOCTOR = re.compile(r"\b(\w+(?:teenth|st|nd|rd|th)|War|Fugitive) Doctor\b", re.I)


def is_doctor_who(name: str, block: str) -> bool:
    """Funko names its Doctor Who images "DoctorWho" or "DrWho"; the Pop's own
    name ("Pop! River Song") often doesn't mention the show."""
    return bool(re.search(r"doctor[ _-]?who|dr[ _-]?who", block, re.I))


def classify_type(version: str) -> str:
    v = version.lower()
    if "rides" in v:
        return "Pop! Rides"
    if "6 inch" in v:
        return 'Super 6"'
    return "Pop!"


def classify_rarity(version: str, exclusive: str) -> str:
    v = version.lower()
    for key, label in [
        ("chase", "Chase"),
        ("glow", "Glow in the Dark"),
        ("diamond", "Diamond"),
        ("metallic", "Metallic"),
        ("flocked", "Flocked"),
    ]:
        if key in v:
            return label
    return "Exclusive" if exclusive else "Shared"


def classify_shop(name: str) -> tuple[str, str]:
    """(line, character) for a Pop that only Funko's shop knows about."""
    if re.search(r"tardis", name, re.I):
        return "TARDIS", "TARDIS"
    if re.search(r"dalek", name, re.I):
        return "FOE", "Daleks"
    m = DOCTOR.search(name)
    if m:
        return "DOC", m.group(0).title()
    for row in CHECKLIST:
        if row[6].lower() in name.lower():
            return row[4], row[6]
    return "ALLY", name


def build_cards() -> list[dict]:
    cards = []
    for number, variant, name, version, line, exclusive, story, image, pid in CHECKLIST:
        full_name = f"{name}{f' ({version})' if version else ''} #{number}"
        cards.append(
            {
                "id": int(f"18{number:04d}{variant}"),
                "fullName": full_name,
                "name": name,
                "version": version or full_name,
                "rarity": classify_rarity(version, exclusive),
                "setCode": line,
                "setName": LINE_NAMES[line],
                "story": story,
                "type": classify_type(version),
                "color": exclusive or "Common retail",
                "thumb": image,
                "full": image,
                "number": number,
                "source": "checklist",
                "url": None,
            }
        )

    known = {row[8] for row in CHECKLIST if row[8]}
    for fr in scrape_funko(SEARCHES, is_doctor_who):
        if fr["pid"] in known:
            continue
        name = re.sub(r"^Pop!\s*", "", fr["name"], flags=re.I).strip()
        version = ""
        vm = re.match(r"^(.+?)\s*\((.+)\)\s*$", name)
        if vm:
            name, version = vm.group(1).strip(), vm.group(2).strip()
        line, story = classify_shop(name)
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

    cards.sort(
        key=lambda c: (
            LINE_ORDER[c["setCode"]],
            c["number"] is None,
            c["number"] or 0,
            c["id"],
        )
    )
    return cards


def main() -> None:
    path = DATA / "dw-cards.json"
    cards = build_cards()
    previous = load_previous(path)
    carry_history(cards, previous, lambda c: c.get("rarity") or "Shared")
    if not previous:
        # First build: years-old Pops aren't "newly listed".
        for c in cards:
            c.pop("firstListed", None)

    order = ["Shared", "Exclusive", "Chase", "Glow in the Dark", "Flocked", "Diamond", "Metallic"]
    present = {c["rarity"] for c in cards}
    out = {
        "generated": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "count": len(cards),
        "sets": [
            {"code": k, "name": LINE_NAMES[k], "releaseDate": None, "type": "series", "number": n}
            for k, n in LINE_ORDER.items()
        ],
        "rarities": [r for r in order if r in present],
        "stories": sorted({c["story"] for c in cards}),
        "cards": cards,
        "sources": {
            "checklist": "Curated Doctor Who Funko Pop checklist",
            "funko": "Funko.com Doctor Who search",
        },
    }
    path.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"Wrote {path} ({len(cards)} pops)")


if __name__ == "__main__":
    main()
