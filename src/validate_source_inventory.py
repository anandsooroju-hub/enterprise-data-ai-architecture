#!/usr/bin/env python3
"""Validate the Lab 01 supplier source inventory using only the Python standard library."""
from __future__ import annotations

import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "labs" / "01-discovery" / "01-source-inventory.csv"
REQUIRED_COLUMNS = {
    "source_id",
    "source_name",
    "business_domain",
    "supplier_data_role",
    "source_of_truth_status",
    "source_change_frequency",
    "current_ingestion_pattern",
    "current_ingestion_frequency",
    "report_refresh_frequency",
    "evidence_status",
}
UNKNOWN_MARKERS = {"", "unknown", "to confirm", "not established", "not established for this source"}


def main() -> int:
    if not CSV_PATH.exists():
        print(f"ERROR: inventory file not found: {CSV_PATH}")
        return 2

    with CSV_PATH.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        columns = set(reader.fieldnames or [])
        missing_columns = REQUIRED_COLUMNS - columns
        if missing_columns:
            print("ERROR: missing required columns: " + ", ".join(sorted(missing_columns)))
            return 2
        rows = list(reader)

    errors: list[str] = []
    warnings: list[str] = []
    seen_ids: set[str] = set()

    for line_number, row in enumerate(rows, start=2):
        source_id = (row.get("source_id") or "").strip()
        source_name = (row.get("source_name") or "").strip()
        if not source_id:
            errors.append(f"Line {line_number}: source_id is blank")
        elif source_id in seen_ids:
            errors.append(f"Line {line_number}: duplicate source_id {source_id}")
        seen_ids.add(source_id)
        if not source_name:
            errors.append(f"Line {line_number}: source_name is blank")

        for field in ("source_change_frequency", "current_ingestion_pattern", "current_ingestion_frequency"):
            value = (row.get(field) or "").strip().lower()
            if value in UNKNOWN_MARKERS:
                warnings.append(f"{source_id or 'Line ' + str(line_number)}: {field} is unknown; do not infer it from report refresh")

        report_value = (row.get("report_refresh_frequency") or "").strip().lower()
        ingestion_value = (row.get("current_ingestion_frequency") or "").strip().lower()
        if report_value not in UNKNOWN_MARKERS and ingestion_value in UNKNOWN_MARKERS:
            warnings.append(f"{source_id}: report refresh is recorded but ingestion frequency is unknown")

    print(f"Inventory: {CSV_PATH.relative_to(ROOT)}")
    print(f"Rows: {len(rows)}")
    print(f"Unique source IDs: {len(seen_ids)}")
    print(f"Errors: {len(errors)}")
    print(f"Discovery warnings: {len(warnings)}")

    if errors:
        print("\nERRORS")
        for item in errors:
            print(f"- {item}")

    if warnings:
        print("\nWARNINGS (expected at discovery stage)")
        for item in warnings:
            print(f"- {item}")

    if not errors:
        print("\nPASS: structure is valid. Unknowns remain visible for discovery follow-up.")
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
