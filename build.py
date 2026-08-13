#!/usr/bin/env python3
"""Build alliance_tournament_store_updated.json from the editable CSV."""
from __future__ import annotations
import csv, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CSV_FILE = ROOT / "alliance_tournament_store_updated.csv"
JSON_FILE = ROOT / "alliance_tournament_store_updated.json"

REQUIRED_COLUMNS = {
    "display_order", "item", "pack_quantity", "cost", "purchase_limit",
    "currency", "rank_requirement", "ops_requirement",
    "emerald_chain_requirement",
}
VALID_CURRENCIES = {
    "Alliance Tournament Credits", "Legendary Tournament Credits",
}
VALID_RANKS = {"Novice", "Apprentice", "Adept", "Expert", "Master"}

def clean(value):
    return "" if value is None else str(value).strip()

def to_int(value, field, row, required=False):
    value = clean(value)
    if not value:
        if required:
            raise ValueError(f"Row {row}: {field} is required.")
        return None
    try:
        return int(value)
    except ValueError as exc:
        raise ValueError(f"Row {row}: {field} must be an integer; got {value!r}") from exc

def validate(item, row):
    if not item["item"]:
        raise ValueError(f"Row {row}: item name cannot be blank.")
    if item["currency"] not in VALID_CURRENCIES:
        raise ValueError(f"Row {row}: invalid currency {item['currency']!r}.")
    if item["pack_quantity"] < 0:
        raise ValueError(f"Row {row}: pack_quantity cannot be negative.")
    if item["cost"] is not None and item["cost"] < 0:
        raise ValueError(f"Row {row}: cost cannot be negative.")
    if item["purchase_limit"] is not None and item["purchase_limit"] < 0:
        raise ValueError(f"Row {row}: purchase_limit cannot be negative.")
    if item["rank_requirement"] and item["rank_requirement"] not in VALID_RANKS:
        raise ValueError(f"Row {row}: invalid rank_requirement {item['rank_requirement']!r}.")
    if item["ops_requirement"] is not None and not 1 <= item["ops_requirement"] <= 80:
        raise ValueError(f"Row {row}: ops_requirement must be 1-80.")
    if item["emerald_chain_requirement"] is not None and not 1 <= item["emerald_chain_requirement"] <= 60:
        raise ValueError(f"Row {row}: emerald_chain_requirement must be 1-60.")

def main():
    if not CSV_FILE.exists():
        raise FileNotFoundError(f"CSV not found: {CSV_FILE}")

    with CSV_FILE.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            raise ValueError("CSV has no header.")
        missing = REQUIRED_COLUMNS - set(reader.fieldnames)
        if missing:
            raise ValueError(f"CSV is missing columns: {', '.join(sorted(missing))}")

        items, orders = [], set()
        names = {}

        for row_no, row in enumerate(reader, start=2):
            item = {
                "display_order": to_int(row.get("display_order"), "display_order", row_no, True),
                "item": clean(row.get("item")),
                "pack_quantity": to_int(row.get("pack_quantity"), "pack_quantity", row_no, True),
                "cost": to_int(row.get("cost"), "cost", row_no),
                "purchase_limit": to_int(row.get("purchase_limit"), "purchase_limit", row_no),
                "currency": clean(row.get("currency")),
                "rank_requirement": clean(row.get("rank_requirement")) or None,
                "ops_requirement": to_int(row.get("ops_requirement"), "ops_requirement", row_no),
                "emerald_chain_requirement": to_int(row.get("emerald_chain_requirement"), "emerald_chain_requirement", row_no),
                "requirement_source": clean(row.get("requirement_source")),
                "requirement_notes": clean(row.get("requirement_notes")),
            }
            validate(item, row_no)

            if item["display_order"] in orders:
                raise ValueError(f"Row {row_no}: duplicate display_order {item['display_order']}.")
            orders.add(item["display_order"])
            names.setdefault(item["item"].casefold(), []).append(row_no)
            items.append(item)

    duplicates = {k:v for k,v in names.items() if len(v) > 1}
    if duplicates:
        print("WARNING: duplicate item names found (allowed):")
        for name, rows in duplicates.items():
            print(f"  {name!r}: CSV rows {rows}")

    items.sort(key=lambda x: x["display_order"])
    JSON_FILE.write_text(json.dumps(items, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print(f"Built {JSON_FILE.name} from {CSV_FILE.name}")
    print(f"Items: {len(items)}")

if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
