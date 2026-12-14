
from pathlib import Path
import sqlite3

root = Path(__file__).resolve().parents[1]

database = root / "data" / "enterprise_mdm.db"
seed_file = root / "sql" / "03_seed_mdm_scenario.sql"

with sqlite3.connect(database) as conn:
    conn.execute("PRAGMA foreign_keys = ON")
    conn.executescript(seed_file.read_text(encoding="utf-8"))

    rows = conn.execute("""
        SELECT
            p.source_system_code,
            p.candidate_value_snapshot,
            p.source_approval_status,
            p.validation_status,
            p.decision_status,
            p.is_current,
            a.rule_status,
            p.decision_reason
        FROM mdm_attribute_provenance p
        JOIN mdm_attribute_authority_ref a
          ON p.authority_rule_id = a.authority_rule_id
        WHERE p.golden_supplier_id = 'SUP10001'
        ORDER BY p.provenance_id
    """).fetchall()

print("\nSUPPLIER MDM DECISION HISTORY\n")

for row in rows:
    print("-" * 65)
    print("Source:", row[0])
    print("Candidate:", row[1])
    print("Approval:", row[2])
    print("Validation:", row[3])
    print("Decision:", row[4])
    print("Current value:", bool(row[5]))
    print("Authority rule:", row[6])
    print("Reason:", row[7])

print("\nRecords loaded:", len(rows))
