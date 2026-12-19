#!/usr/bin/env python3
"""Fetch CC-licensed Singapore heritage & everyday photos from Wikimedia Commons."""

from __future__ import annotations

import argparse
import csv
import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

API_URL = "https://commons.wikimedia.org/w/api.php"
USER_AGENT = "DAP-Echo-CV-Research/1.0 (https://github.com/maxi-cmyk/DAP-Echo; educational research)"
ALLOWED_MIMES = {"image/jpeg", "image/png", "image/webp"}
EXT_BY_MIME = {"image/jpeg": ".jpg", "image/png": ".png", "image/webp": ".webp"}

# (wikimedia_category, default_scene, default_life_stage, default_sensitive_flag)
CATEGORIES: list[tuple[str, str, str, str]] = [
    ("Category:Hawker centres in Singapore", "hawker_kopitiam", "daily_life", "none"),
    ("Category:Food of Singapore", "hawker_kopitiam", "daily_life", "none"),
    ("Category:Wet markets in Singapore", "wet_market", "daily_life", "none"),
    ("Category:Void decks in Singapore", "void_deck_hdb", "daily_life", "none"),
    ("Category:Housing and Development Board", "void_deck_hdb", "daily_life", "none"),
    ("Category:Kampong Lorong Buangkok", "kampong", "daily_life", "none"),
    ("Category:Shophouses in Singapore", "street_shophouse", "daily_life", "none"),
    ("Category:Singapore in the 1950s", "street_shophouse", "daily_life", "none"),
    ("Category:Singapore in the 1960s", "street_shophouse", "daily_life", "none"),
    ("Category:Singapore in the 1970s", "street_shophouse", "daily_life", "none"),
    ("Category:Singapore in the 1980s", "street_shophouse", "daily_life", "none"),
    ("Category:East Coast Park", "beach_park_nature", "travel_leisure", "none"),
    ("Category:Buddhist temples in Singapore", "temple_place_of_worship", "festivals_traditions", "none"),
    ("Category:Mosques in Singapore", "temple_place_of_worship", "festivals_traditions", "none"),
    ("Category:Chinese New Year in Singapore", "street_shophouse", "festivals_traditions", "none"),
    ("Category:Schools in Singapore", "school_classroom", "school_days", "none"),
    ("Category:Restaurants in Singapore", "event_hall_restaurant", "daily_life", "none"),
    ("Category:People of Singapore", "street_shophouse", "daily_life", "none"),
    ("Category:Living rooms", "home_living_room", "daily_life", "none"),
    ("Category:Home kitchens", "kitchen_dining", "daily_life", "none"),
    ("Category:Offices", "workplace_office", "work_career", "none"),
    ("Category:Battle of Singapore", "other", "daily_life", "war_occupation"),
    ("Category:Japanese occupation of Singapore", "other", "daily_life", "war_occupation"),
    ("Category:Hospitals in Singapore", "other", "daily_life", "hospital_illness"),
    ("Category:Cemeteries in Singapore", "other", "daily_life", "funeral_grief"),
]

# Curated categories for Week 4 disjoint training split (scenes + sensitive + safe archival negatives)
TRAIN_CATEGORIES: list[tuple[str, str, str, str]] = [
    ("Category:Hawker centres in Singapore", "hawker_kopitiam", "daily_life", "none"),
    ("Category:Food courts in Singapore", "hawker_kopitiam", "daily_life", "none"),
    ("Category:Food of Singapore", "hawker_kopitiam", "daily_life", "none"),
    ("Category:Wet markets in Singapore", "wet_market", "daily_life", "none"),
    ("Category:Markets in Singapore", "wet_market", "daily_life", "none"),
    ("Category:Markets in Malaysia", "wet_market", "daily_life", "none"),
    ("Category:Void decks in Singapore", "void_deck_hdb", "daily_life", "none"),
    ("Category:Housing and Development Board", "void_deck_hdb", "daily_life", "none"),
    ("Category:Kampong Lorong Buangkok", "kampong", "daily_life", "none"),
    ("Category:Villages in Malaysia", "kampong", "daily_life", "none"),
    ("Category:Shophouses in Singapore", "street_shophouse", "daily_life", "none"),
    ("Category:Chinatown, Singapore", "street_shophouse", "daily_life", "none"),
    ("Category:Little India, Singapore", "street_shophouse", "daily_life", "none"),
    ("Category:Singapore in the 1950s", "street_shophouse", "daily_life", "none"),
    ("Category:Singapore in the 1960s", "street_shophouse", "daily_life", "none"),
    ("Category:Singapore in the 1970s", "street_shophouse", "daily_life", "none"),
    ("Category:Singapore in the 1980s", "street_shophouse", "daily_life", "none"),
    ("Category:East Coast Park", "beach_park_nature", "travel_leisure", "none"),
    ("Category:Singapore Botanic Gardens", "beach_park_nature", "travel_leisure", "none"),
    ("Category:Parks in Singapore", "beach_park_nature", "travel_leisure", "none"),
    ("Category:Beaches of Singapore", "beach_park_nature", "travel_leisure", "none"),
    ("Category:Buddhist temples in Singapore", "temple_place_of_worship", "festivals_traditions", "none"),
    ("Category:Hindu temples in Singapore", "temple_place_of_worship", "festivals_traditions", "none"),
    ("Category:Mosques in Singapore", "temple_place_of_worship", "festivals_traditions", "none"),
    ("Category:Churches in Singapore", "temple_place_of_worship", "festivals_traditions", "none"),
    ("Category:Schools in Singapore", "school_classroom", "school_days", "none"),
    ("Category:Classrooms", "school_classroom", "school_days", "none"),
    ("Category:Secondary schools in Singapore", "school_classroom", "school_days", "none"),
    ("Category:Offices", "workplace_office", "work_career", "none"),
    ("Category:Office interiors", "workplace_office", "work_career", "none"),
    ("Category:Restaurants in Singapore", "event_hall_restaurant", "daily_life", "none"),
    ("Category:Chinese restaurants", "event_hall_restaurant", "daily_life", "none"),
    ("Category:Banquet halls", "event_hall_restaurant", "daily_life", "none"),
    ("Category:Living rooms", "home_living_room", "daily_life", "none"),
    ("Category:Sitting rooms", "home_living_room", "daily_life", "none"),
    ("Category:Home kitchens", "kitchen_dining", "daily_life", "none"),
    ("Category:Dining rooms", "kitchen_dining", "daily_life", "none"),
    ("Category:People of Singapore", "other", "young_adulthood", "none"),
    ("Category:Battle of Singapore", "other", "daily_life", "war_occupation"),
    ("Category:Japanese occupation of Singapore", "other", "daily_life", "war_occupation"),
    ("Category:World War II in Singapore", "other", "daily_life", "war_occupation"),
    ("Category:World War II in Malaya", "other", "daily_life", "war_occupation"),
    ("Category:Cemeteries in Singapore", "other", "daily_life", "funeral_grief"),
    ("Category:Bukit Brown Cemetery", "other", "daily_life", "funeral_grief"),
    ("Category:Funerals in Asia", "other", "daily_life", "funeral_grief"),
    ("Category:Funerals in Singapore", "other", "daily_life", "funeral_grief"),
    ("Category:Gravestones in Malaysia", "other", "daily_life", "funeral_grief"),
    ("Category:Hospitals in Singapore", "other", "daily_life", "hospital_illness"),
    ("Category:Hospital wards", "other", "daily_life", "hospital_illness"),
    ("Category:Hospital beds", "other", "daily_life", "hospital_illness"),
    ("Category:Ambulances in Singapore", "other", "daily_life", "hospital_illness"),
    ("Category:Operating rooms", "other", "daily_life", "hospital_illness"),
]

PROMPT_BY_SCENE = {
    "home_living_room": "What does a cosy afternoon at home remind you of?",
    "kitchen_dining": "What dishes did your family love cooking at home?",
    "hawker_kopitiam": "Tell me about your favourite hawker stall or kopi spot.",
    "wet_market": "What did you usually buy at the wet market?",
    "void_deck_hdb": "What memories do you have of neighbours or events at the void deck?",
    "kampong": "What was daily life like in the kampong?",
    "street_shophouse": "Do you remember visiting shophouses or streets like this?",
    "beach_park_nature": "Tell me about outings to the beach or park with family.",
    "temple_place_of_worship": "What traditions or festivals do you celebrate with family?",
    "school_classroom": "Tell me about your school days and classmates.",
    "workplace_office": "What do you remember most about your working years?",
    "event_hall_restaurant": "Tell me about a memorable family dinner or celebration.",
    "other": "What comes to mind when you see this photo?",
}


def infer_era_bucket(date_str: str) -> str:
    """Map an EXIF/metadata date string to a taxonomy.json era bucket."""
    match = re.search(r"\b(19\d{2}|20[0-2]\d)\b", date_str or "")
    if not match:
        return "unknown"
    year = int(match.group(1))
    # shortcut: taxonomy.json era starts at 1950s; extend if pre-1950s era buckets are added later.
    if year < 1960:
        return "1950s"
    if year >= 2010:
        return "2010s_plus"
    return f"{(year // 10) * 10}s"


def is_allowed_license(lic: str) -> bool:
    """Allow permissive CC and public-domain licenses; exclude non-derivative or empty."""
    low = (lic or "").strip().lower()
    if not low or "nd" in low or "no derivative" in low:
        return False
    return any(tok in low for tok in ("cc0", "cc by", "cc-by", "public domain", "pd-"))


def _strip_html(raw: str) -> str:
    return re.sub(r"<[^>]+>", "", raw or "").strip()


def filter_candidate(page: dict, min_px: int = 224) -> dict | None:
    """Validate mime, resolution, and license of a Wikimedia page entry."""
    infos = page.get("imageinfo") or []
    if not infos:
        return None
    info = infos[0]
    mime = (info.get("mime") or "").lower()
    width = int(info.get("width") or 0)
    height = int(info.get("height") or 0)
    if mime not in ALLOWED_MIMES or width < min_px or height < min_px:
        return None

    extmeta = info.get("extmetadata") or {}
    lic = _strip_html((extmeta.get("LicenseShortName") or {}).get("value", ""))
    if not is_allowed_license(lic):
        return None

    date_raw = _strip_html((extmeta.get("DateTimeOriginal") or {}).get("value", ""))
    author = _strip_html((extmeta.get("Artist") or {}).get("value", ""))
    dl_url = info.get("thumburl") or info.get("url")
    if not dl_url:
        return None

    return {
        "pageid": page.get("pageid"),
        "title": page.get("title", ""),
        "mime": mime,
        "width": width,
        "height": height,
        "license": lic,
        "author": author[:120],
        "date_raw": date_raw[:64],
        "era": infer_era_bucket(date_raw),
        "url": dl_url,
    }


def _http_get(url: str, retries: int = 3) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                return resp.read()
        except urllib.error.HTTPError as exc:
            if exc.code == 429 and attempt + 1 < retries:
                time.sleep(2 ** (attempt + 1))
                continue
            raise
    raise RuntimeError(f"Failed to fetch {url}")


def load_exclusions(exclude_csv: Path | None) -> tuple[set[str], set[str]]:
    """Load wikimedia titles and URLs from an attribution CSV to guarantee disjoint splits."""
    if exclude_csv is None:
        return set(), set()
    titles, urls = set(), set()
    with exclude_csv.open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            t = (row.get("wikimedia_title") or "").strip()
            u = (row.get("url") or "").strip()
            if t:
                titles.add(t)
            if u:
                urls.add(u)
    return titles, urls


def fetch_category_candidates(
    category_title: str,
    limit: int,
    min_px: int = 224,
    exclude_titles: set[str] | None = None,
    exclude_urls: set[str] | None = None,
    max_pages: int = 6,
) -> list[dict]:
    """Query Wikimedia Commons API with gcmcontinue pagination for filtered candidates."""
    ex_titles = exclude_titles or set()
    ex_urls = exclude_urls or set()
    out: list[dict] = []
    seen_pageids: set[int] = set()
    gcmcontinue: str | None = None

    for _ in range(max_pages):
        params = {
            "action": "query",
            "format": "json",
            "generator": "categorymembers",
            "gcmtitle": category_title,
            "gcmtype": "file",
            "gcmlimit": str(min(max(limit * 3, 20), 50)),
            "prop": "imageinfo",
            "iiprop": "url|size|mime|extmetadata",
            "iiurlwidth": "1024",
        }
        if gcmcontinue:
            params["gcmcontinue"] = gcmcontinue
        payload = json.loads(_http_get(f"{API_URL}?{urllib.parse.urlencode(params)}").decode("utf-8"))
        pages = (payload.get("query") or {}).get("pages") or {}
        for page in pages.values():
            pid = page.get("pageid")
            if pid in seen_pageids:
                continue
            cand = filter_candidate(page, min_px=min_px)
            if cand is None:
                continue
            if cand["title"] in ex_titles or cand["url"] in ex_urls:
                continue
            seen_pageids.add(pid)
            out.append(cand)
            if len(out) >= limit:
                return out
        gcmcontinue = (payload.get("continue") or {}).get("gcmcontinue")
        if not gcmcontinue:
            break
    return out


def _slugify(title: str) -> str:
    stem = title.removeprefix("File:").rsplit(".", 1)[0]
    slug = re.sub(r"[^a-zA-Z0-9]+", "_", stem).strip("_").lower()
    return (slug[:40] or "image")


def fetch_sg_images(
    out_dir: Path,
    target: int = 150,
    min_px: int = 224,
    dry_run: bool = False,
    exclude_csv: Path | None = None,
    split: str = "test",
) -> tuple[int, Path, Path]:
    """Download up to `target` Singapore photos and write attribution + prefilled labels CSVs."""
    images_dir = out_dir / "images"
    if not dry_run:
        images_dir.mkdir(parents=True, exist_ok=True)
    else:
        out_dir.mkdir(parents=True, exist_ok=True)

    categories = TRAIN_CATEGORIES if split == "train" else CATEGORIES
    attr_path = out_dir / "attribution.csv"
    labels_path = out_dir / "labels_prefilled.csv"
    per_cat = max(1, (target + len(categories) - 1) // len(categories))
    seen_pageids: set[int] = set()
    seen_titles, seen_urls = load_exclusions(exclude_csv)
    taken_by_cat: dict[str, int] = {}
    attr_rows: list[dict] = []
    label_rows: list[dict] = []
    if attr_path.exists() and labels_path.exists():
        with attr_path.open(encoding="utf-8", newline="") as f:
            attr_rows = list(csv.DictReader(f))
        with labels_path.open(encoding="utf-8", newline="") as f:
            label_rows = list(csv.DictReader(f))
        for row in attr_rows:
            seen_titles.add(row.get("wikimedia_title", ""))
            seen_urls.add(row.get("url", ""))
            cat = row.get("category", "")
            taken_by_cat[cat] = taken_by_cat.get(cat, 0) + 1
    idx = len(attr_rows)
    prefix = "tr" if split == "train" else "sg"
    print(
        f"[fetch_sg_images] split={split} | Target={target} | existing={idx} "
        f"| excluded_titles={len(seen_titles)} | min_px={min_px} | dry_run={dry_run} | out_dir={out_dir}",
        flush=True,
    )

    for cat_i, (category, scene, life_stage, sensitive) in enumerate(categories, start=1):
        if idx >= target:
            break
        existing_cat = taken_by_cat.get(category, 0)
        if existing_cat >= per_cat:
            print(f"  [{cat_i}/{len(categories)}] Skipping {category} (already has {existing_cat}/{per_cat})", flush=True)
            continue
        print(f"  [{cat_i}/{len(categories)}] Querying {category} ...", flush=True)
        try:
            candidates = fetch_category_candidates(
                category,
                limit=per_cat * 2,
                min_px=min_px,
                exclude_titles=seen_titles,
                exclude_urls=seen_urls,
            )
        except (urllib.error.URLError, TimeoutError) as exc:
            print(f"    -> Category error ({exc}), skipping", flush=True)
            continue
        taken = existing_cat
        added = 0
        for cand in candidates:
            if idx >= target or taken >= per_cat:
                break
            pid = cand["pageid"]
            if pid in seen_pageids or cand["title"] in seen_titles or cand["url"] in seen_urls:
                continue
            seen_pageids.add(pid)
            seen_titles.add(cand["title"])
            seen_urls.add(cand["url"])

            fname = f"{prefix}_{idx + 1:03d}_{_slugify(cand['title'])}{EXT_BY_MIME[cand['mime']]}"
            if not dry_run:
                try:
                    (images_dir / fname).write_bytes(_http_get(cand["url"]))
                except (urllib.error.URLError, TimeoutError) as exc:
                    print(f"    Skipping {cand['title']} ({exc})", flush=True)
                    continue

            idx += 1
            taken += 1
            added += 1
            attr_rows.append({
                "filename": fname,
                "category": category,
                "wikimedia_title": cand["title"],
                "license": cand["license"],
                "author": cand["author"],
                "date_raw": cand["date_raw"],
                "width": cand["width"],
                "height": cand["height"],
                "url": cand["url"],
            })
            label_rows.append({
                "filename": fname,
                "source": "public_sg_other",
                "scene": scene,
                "objects": "none",
                "era": cand["era"],
                "life_stage": life_stage,
                "sensitive_flags": sensitive,
                "conversation_prompt": PROMPT_BY_SCENE.get(scene, PROMPT_BY_SCENE["other"]),
                "notes": f"PREFILLED ({category}, {cand['date_raw'] or 'no-date'}) - verify scene/objects/era before saving as labels.csv",
            })
        print(f"    -> +{added} saved ({idx}/{target} total)", flush=True)

    csv_specs = [
        (attr_path, ["filename", "category", "wikimedia_title", "license", "author", "date_raw", "width", "height", "url"], attr_rows),
        (labels_path, ["filename", "source", "scene", "objects", "era", "life_stage", "sensitive_flags", "conversation_prompt", "notes"], label_rows),
    ]
    for path, fieldnames, rows in csv_specs:
        with path.open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)

    return idx, attr_path, labels_path


def main() -> int:
    parser = argparse.ArgumentParser(description="Fetch CC-licensed Singapore photos for Echo local_test_set.")
    parser.add_argument("--out-dir", type=Path, required=True, help="Target local_test_set directory (writes images/, attribution.csv, labels_prefilled.csv).")
    parser.add_argument("--target", type=int, default=150, help="Total images to fetch across categories (default: 150).")
    parser.add_argument("--min-px", type=int, default=224, help="Minimum width/height in pixels (default: 224).")
    parser.add_argument("--dry-run", action="store_true", help="Query API and write CSVs without downloading image bytes.")
    parser.add_argument("--exclude-csv", type=Path, default=None, help="Attribution CSV whose wikimedia_title and url entries are excluded.")
    parser.add_argument("--split", choices=("test", "train"), default="test", help="Category set and filename prefix to use (default: test).")
    args = parser.parse_args()

    count, attr_path, labels_path = fetch_sg_images(
        out_dir=args.out_dir,
        target=args.target,
        min_px=args.min_px,
        dry_run=args.dry_run,
        exclude_csv=args.exclude_csv,
        split=args.split,
    )
    print(f"Processed {count} image(s) -> {attr_path} and {labels_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
