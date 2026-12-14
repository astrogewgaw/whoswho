"""
Refresh the Who's Who database from the published Google Sheet.

Writes data/whoswho.csv (read by the Quarto site) and updates the
statistics badges in README.md. Uses only the standard library.

    python scripts/update.py            # fetch, write, update README
    python scripts/update.py --stats    # only print statistics of the local CSV
"""

import csv
import io
import re
import sys
import urllib.parse
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "whoswho.csv"
README = ROOT / "README.md"

SHEET_URL = (
    "https://docs.google.com/spreadsheets/d/e/"
    "2PACX-1vQkbCd9kEllq5SpaH13VxJEtw1k7eN3VdFTQetTP7udL10I0U-erve4IqotzOhDlp9ug-7ANoFqGpka"
    "/pub?gid=690927575&single=true&output=csv"
)

# Twitter is optional, so it is left out of the mean coverage (as before).
OPTIONAL = {"Twitter"}


def fetch() -> list[dict]:
    with urlopen(SHEET_URL, timeout=60) as r:
        text = r.read().decode("utf-8")
    return list(csv.DictReader(io.StringIO(text)))


def load() -> list[dict]:
    with open(DATA, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def save(rows: list[dict]) -> None:
    DATA.parent.mkdir(parents=True, exist_ok=True)
    with open(DATA, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def has(v) -> bool:
    return v is not None and str(v).strip() != ""


def statistics(rows: list[dict]) -> dict:
    count = len(rows)
    columns = list(rows[0].keys()) if rows else []
    coverages = {c: round(100 * sum(has(r[c]) for r in rows) / count, 2) for c in columns}
    required = [v for c, v in coverages.items() if c not in OPTIONAL]
    return {
        "count": count,
        "contactable": sum(has(r.get("Email")) or has(r.get("Twitter")) for r in rows),
        "tweeters": sum(has(r.get("Twitter")) for r in rows),
        "coverages": coverages,
        "mean_coverage": round(sum(required) / len(required), 2) if required else 0.0,
    }


def update_readme(stats: dict) -> None:
    updated = datetime.now(timezone.utc).strftime("%A %d %B, %Y %I:%M:%S %p UTC")
    subs = {
        "count": f"Astrochemists-{stats['count']}-",
        "contactable": f"Contactable-{stats['contactable']}-",
        "tweeters": f"Tweeters-{stats['tweeters']}-",
        "updated": f"Last%20Updated-{urllib.parse.quote(updated)}-",
    }
    pattern = {
        "count": r"Astrochemists-[^-]*-",
        "contactable": r"Contactable-[^-]*-",
        "tweeters": r"Tweeters-[^-]*-",
        "updated": r"Last%20Updated-.*?-(?=purple)",
    }
    text = README.read_text(encoding="utf-8")
    for key, pat in pattern.items():
        text = re.sub(rf"(^\[{key}\]: \S*?/badge/){pat}", lambda m: m.group(1) + subs[key], text, flags=re.M)
    README.write_text(text, encoding="utf-8")


def report(stats: dict) -> None:
    print(f"Total count:               {stats['count']}")
    print(f"Contactable astrochemists: {stats['contactable']}")
    print(f"Astrochemists tweeting:    {stats['tweeters']}")
    for col, cov in stats["coverages"].items():
        print(f"  {col + ' coverage:':<24} {cov:6.2f} %")
    print(f"Mean coverage:             {stats['mean_coverage']} % (excluding Twitter)")


def main() -> None:
    if "--stats" in sys.argv:
        report(statistics(load()))
        return
    rows = fetch()
    if not rows:
        sys.exit("Fetched sheet is empty; refusing to overwrite the database.")
    save(rows)
    stats = statistics(rows)
    update_readme(stats)
    report(stats)


if __name__ == "__main__":
    main()
