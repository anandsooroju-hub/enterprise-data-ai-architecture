"""Build a small, repeatable supplier procurement medallion warehouse in SQLite."""
from __future__ import annotations

import argparse
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DB = ROOT / "data" / "medallion_warehouse.db"

SOURCES = [
    ("SAP_ERP_1", "SUP10001", "ABC Industrial Ltd", "INV-1001", "2026-12-01", 12500.00, "USD", "PAID"),
    ("SAP_ERP_1", "SUP10002", "Northstar Turbines LLC", "INV-1002", "2026-12-02", 8400.50, "USD", "OPEN"),
    ("SAP_ERP_2", "SUP20001", "ABC Industrial Limited", "INV-2001", "2026-12-03", 3200.00, "USD", "PAID"),
    ("PROCUREMENT", "SUP10003", "GreenGrid Services", "PO-3001", "2026-12-04", 5100.00, "USD", "APPROVED"),
    ("FINANCE_AP", "SUP10001", "ABC Industrial Ltd", "INV-1003", "2026-12-05", 2200.00, "USD", "OPEN"),
]

DDL = """
CREATE TABLE IF NOT EXISTS bronze_supplier_activity (
  source_system TEXT NOT NULL, source_supplier_id TEXT NOT NULL,
  supplier_name_raw TEXT NOT NULL, document_id TEXT NOT NULL,
  activity_date TEXT NOT NULL, amount REAL NOT NULL, currency TEXT NOT NULL,
  source_status TEXT NOT NULL, ingested_at TEXT NOT NULL,
  PRIMARY KEY (source_system, document_id)
);
CREATE TABLE IF NOT EXISTS silver_supplier_activity (
  activity_id INTEGER PRIMARY KEY, source_system TEXT NOT NULL,
  source_supplier_id TEXT NOT NULL, supplier_name TEXT NOT NULL,
  document_id TEXT NOT NULL, activity_date TEXT NOT NULL,
  amount REAL NOT NULL, currency TEXT NOT NULL,
  activity_status TEXT NOT NULL, quality_status TEXT NOT NULL,
  UNIQUE(source_system, document_id)
);
CREATE TABLE IF NOT EXISTS dim_supplier (
  supplier_key INTEGER PRIMARY KEY, supplier_id TEXT NOT NULL UNIQUE,
  supplier_name TEXT NOT NULL, supplier_status TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS dim_date (
  date_key INTEGER PRIMARY KEY, full_date TEXT NOT NULL UNIQUE,
  year INTEGER NOT NULL, month INTEGER NOT NULL, day INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS fact_supplier_activity (
  activity_key INTEGER PRIMARY KEY, supplier_key INTEGER NOT NULL,
  date_key INTEGER NOT NULL, source_system TEXT NOT NULL,
  document_id TEXT NOT NULL, amount REAL NOT NULL, currency TEXT NOT NULL,
  activity_status TEXT NOT NULL,
  FOREIGN KEY(supplier_key) REFERENCES dim_supplier(supplier_key),
  FOREIGN KEY(date_key) REFERENCES dim_date(date_key),
  UNIQUE(source_system, document_id)
);
"""


def build(db_path: Path) -> dict[str, int]:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(db_path)
    con.execute("PRAGMA foreign_keys = ON")
    try:
        con.executescript(DDL)
        # Replace this demonstration batch so reruns produce the same warehouse.
        for table in ("fact_supplier_activity", "dim_date", "dim_supplier", "silver_supplier_activity", "bronze_supplier_activity"):
            con.execute(f"DELETE FROM {table}")
        con.executemany(
            "INSERT INTO bronze_supplier_activity VALUES (?, ?, ?, ?, ?, ?, ?, ?, datetime('now'))",
            SOURCES,
        )
        con.execute("""INSERT INTO silver_supplier_activity
          (source_system,source_supplier_id,supplier_name,document_id,activity_date,amount,currency,activity_status,quality_status)
          SELECT source_system, trim(source_supplier_id), trim(supplier_name_raw), trim(document_id),
                 activity_date, amount, upper(currency), upper(source_status),
                 CASE WHEN trim(source_supplier_id) <> '' AND amount >= 0 THEN 'VALID' ELSE 'REVIEW' END
          FROM bronze_supplier_activity""")
        # This lab uses the source supplier id as a stable conformed key; production MDM should supply the golden id.
        suppliers = con.execute("SELECT source_supplier_id, MIN(supplier_name) FROM silver_supplier_activity GROUP BY source_supplier_id ORDER BY source_supplier_id").fetchall()
        con.executemany("INSERT INTO dim_supplier(supplier_id,supplier_name,supplier_status) VALUES (?,?,'ACTIVE')", suppliers)
        dates = con.execute("SELECT DISTINCT activity_date FROM silver_supplier_activity ORDER BY activity_date").fetchall()
        con.executemany("INSERT INTO dim_date(full_date,year,month,day) VALUES (?, CAST(substr(?,1,4) AS INTEGER), CAST(substr(?,6,2) AS INTEGER), CAST(substr(?,9,2) AS INTEGER))", [(d[0], d[0], d[0], d[0]) for d in dates])
        con.execute("""INSERT INTO fact_supplier_activity(supplier_key,date_key,source_system,document_id,amount,currency,activity_status)
          SELECT s.supplier_key,d.date_key,a.source_system,a.document_id,a.amount,a.currency,a.activity_status
          FROM silver_supplier_activity a JOIN dim_supplier s ON s.supplier_id=a.source_supplier_id
          JOIN dim_date d ON d.full_date=a.activity_date WHERE a.quality_status='VALID'""")
        con.commit()
        return {t: con.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0] for t in ("bronze_supplier_activity", "silver_supplier_activity", "dim_supplier", "dim_date", "fact_supplier_activity")}
    finally:
        con.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, default=DEFAULT_DB, help="SQLite warehouse path")
    args = parser.parse_args()
    for layer, count in build(args.db).items():
        print(f"{layer}: {count} rows")
    print(f"Warehouse: {args.db}")
