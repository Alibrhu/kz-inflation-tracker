"""
Downloads official weekly average prices of 31 basic foods in Shymkent from stat.gov.kz
and saves them to data/official_weekly.csv:
    date, product, shymkent_kzt, kazakhstan_kzt

Prices are in tenge per kilogram (or per litre / per ten eggs, as the product name says).
Already saved weeks are not downloaded again.

    python update_official_weekly.py
"""

import csv
import html
import io
import re
import sys
from pathlib import Path

import openpyxl
import requests

SITE = "https://stat.gov.kz"
# "Индекс цен и средние цены на социально-значимые продовольственные товары", all releases of a year
LIST_URL = SITE + "/ru/industries/economy/prices/spreadsheets/?name=19060&year={year}"
OUT_FILE = Path(__file__).parent / "data" / "official_weekly.csv"
START = "2026-09-09"   # the last releases before our own prices start
MONTHS = {m: i for i, m in enumerate(
    "января февраля марта апреля мая июня июля августа сентября октября ноября декабря".split(), 1)}


def releases(year: int) -> dict:
    """date -> file address, read from the page with the list of releases"""
    page = requests.get(LIST_URL.format(year=year), timeout=60)
    page.raise_for_status()
    found = {}
    for path, text in re.findall(r'href="(/api/iblock/element/\d+/file/ru/)"[^>]*>(.*?)</a>', page.text, flags=re.S):
        d = re.search(r"на\s+(\d+)\s+(\w+)\s+(\d{4})", html.unescape(re.sub("<[^>]+>", " ", text)))
        if d and d.group(2) in MONTHS:
            found[f"{d.group(3)}-{MONTHS[d.group(2)]:02d}-{int(d.group(1)):02d}"] = SITE + path
    return found


def parse(content: bytes) -> list:
    """Finds the sheet with average prices and returns (product, Shymkent, Kazakhstan)"""
    for ws in openpyxl.load_workbook(io.BytesIO(content), data_only=True):
        rows = list(ws.iter_rows(values_only=True))
        if not any("Средние цены" in str(c) for r in rows[:3] for c in r):
            continue
        header = next((i for i, r in enumerate(rows) if any("Шымкент" in str(c) for c in r)), None)
        if header is None:
            continue
        col = next(i for i, c in enumerate(rows[header]) if "Шымкент" in str(c))
        return [(" ".join(str(r[0]).split()), r[col], r[1]) for r in rows[header + 1:]
                if r[0] and isinstance(r[col], (int, float))]
    return []


def main(years: list) -> None:
    saved = []
    if OUT_FILE.exists():
        with OUT_FILE.open(encoding="utf-8") as f:
            saved = [tuple(r) for r in csv.reader(f)][1:]
    have = {r[0] for r in saved}
    for year in years:
        for date, url in sorted(releases(year).items()):
            if date < START or date in have:
                continue
            r = requests.get(url, timeout=60)
            r.raise_for_status()
            rows = parse(r.content)
            print(date, len(rows), "products")
            saved += [(date, *row) for row in rows]
    if not saved:
        raise SystemExit("Nothing parsed: stat.gov.kz may have changed the page")
    saved.sort(key=lambda r: (r[0], r[1]))
    with OUT_FILE.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["date", "product", "shymkent_kzt", "kazakhstan_kzt"])
        w.writerows(saved)
    print(f"Saved {len(saved)} rows to {OUT_FILE} (latest: {saved[-1][0]})")


if __name__ == "__main__":
    import datetime
    this_year = datetime.date.today().year
    main([int(a) for a in sys.argv[1:]] or [this_year - 1, this_year])
