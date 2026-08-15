#!/usr/bin/env python3
from pathlib import Path
import csv, json

ROOT = Path(__file__).resolve().parent
CSV_FILE = ROOT / "alliance_tournament_store.csv"
JSON_FILE = ROOT / "alliance_tournament_store.json"

CATEGORIES = {"Artifact", "Tech", "Officers", "Ships Bps and Refits", "Primes", "Others"}
CURRENCIES = {"Alliance Tournament Credits", "Legendary Tournament Credits"}
RANKS = {"Novice", "Apprentice", "Adept", "Expert", "Master"}


def integer(v, field, row, required=False):
    v = str(v or "").strip()
    if not v:
        if required:
            raise ValueError(f"Row {row}: {field} is required")
        return None
    try:
        return int(v)
    except ValueError:
        raise ValueError(f"Row {row}: {field} must be an integer")


def main():
    with CSV_FILE.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        required = {
            "display_order", "item", "category", "pack_quantity", "cost",
            "purchase_limit", "currency", "rank_requirement", "ops_requirement",
            "emerald_chain_requirement",
        }
        missing = required - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"Missing columns: {sorted(missing)}")

        items = []
        for row_no, row in enumerate(reader, 2):
            x = {
                "display_order": integer(row["display_order"], "display_order", row_no, True),
                "item": str(row["item"]).strip(),
                "category": str(row["category"]).strip(),
                "pack_quantity": integer(row["pack_quantity"], "pack_quantity", row_no, True),
                "cost": integer(row["cost"], "cost", row_no),
                "purchase_limit": integer(row["purchase_limit"], "purchase_limit", row_no),
                "currency": str(row["currency"]).strip(),
                "rank_requirement": str(row.get("rank_requirement") or "").strip() or None,
                "ops_requirement": integer(row.get("ops_requirement"), "ops_requirement", row_no),
                "emerald_chain_requirement": integer(row.get("emerald_chain_requirement"), "emerald_chain_requirement", row_no),
                "requirement_source": str(row.get("requirement_source") or "").strip(),
                "requirement_notes": str(row.get("requirement_notes") or "").strip(),
            }

            if x["category"] not in CATEGORIES:
                raise ValueError(f"Row {row_no}: invalid category {x['category']!r}")
            if x["currency"] not in CURRENCIES:
                raise ValueError(f"Row {row_no}: invalid currency {x['currency']!r}")
            if x["rank_requirement"] and x["rank_requirement"] not in RANKS:
                raise ValueError(f"Row {row_no}: invalid rank {x['rank_requirement']!r}")
            if x["ops_requirement"] is not None and not 1 <= x["ops_requirement"] <= 80:
                raise ValueError(f"Row {row_no}: Ops must be 1-80")
            if x["emerald_chain_requirement"] is not None and not 1 <= x["emerald_chain_requirement"] <= 60:
                raise ValueError(f"Row {row_no}: Emerald Chain must be 1-60")

            items.append(x)

    items.sort(key=lambda x: x["display_order"])
    JSON_FILE.write_text(
        json.dumps(items, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(f"Generated {JSON_FILE.name} with {len(items)} items.")


if __name__ == "__main__":
    main()
