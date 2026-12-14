
from pathlib import Path
import sqlite3

root = Path(__file__).resolve().parents[1]
db_path = root / "data" / "enterprise_mdm.db"

create_table = """
CREATE TABLE IF NOT EXISTS supplier_golden_attribute (
    golden_supplier_id TEXT NOT NULL,
    attribute_name TEXT NOT NULL,
    current_value TEXT NOT NULL,
    source_system_code TEXT NOT NULL,
    source_record_id TEXT NOT NULL,
    authority_rule_id INTEGER NOT NULL,
    provenance_id INTEGER NOT NULL,
    source_updated_at TEXT,
    selected_at TEXT NOT NULL,

    PRIMARY KEY (golden_supplier_id, attribute_name),

    FOREIGN KEY (golden_supplier_id)
        REFERENCES supplier_golden_record(golden_supplier_id),

    FOREIGN KEY (authority_rule_id)
        REFERENCES mdm_attribute_authority_ref(authority_rule_id),

    FOREIGN KEY (provenance_id)
        REFERENCES mdm_attribute_provenance(provenance_id)
)
"""

with sqlite3.connect(db_path) as conn:
    conn.execute("PRAGMA foreign_keys = ON")
    conn.execute(create_table)

    count = conn.execute("""
        SELECT COUNT(*)
        FROM mdm_attribute_provenance
    """).fetchone()[0]

    if count == 0:
        raise RuntimeError(
            "No seed records found. Run src/load_mdm_scenario.py first."
        )

    # Retrieve only valid, approved current decisions.
    selected = conn.execute("""
        SELECT
            p.golden_supplier_id,
            p.attribute_name,
            p.candidate_value_snapshot,
            p.source_system_code,
            p.source_record_id,
            p.authority_rule_id,
            p.provenance_id,
            p.source_updated_at,
            p.selected_at
        FROM mdm_attribute_provenance p
        JOIN mdm_attribute_authority_ref a
          ON p.authority_rule_id = a.authority_rule_id
        WHERE p.is_current = 1
          AND p.decision_status = 'SELECTED'
          AND p.source_approval_status = 'APPROVED'
          AND p.validation_status = 'PASSED'
          AND a.rule_status = 'APPROVED'
    """).fetchall()

    for row in selected:
        conn.execute("""
            INSERT INTO supplier_golden_attribute (
                golden_supplier_id,
                attribute_name,
                current_value,
                source_system_code,
                source_record_id,
                authority_rule_id,
                provenance_id,
                source_updated_at,
                selected_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(golden_supplier_id, attribute_name)
            DO UPDATE SET
                current_value = excluded.current_value,
                source_system_code = excluded.source_system_code,
                source_record_id = excluded.source_record_id,
                authority_rule_id = excluded.authority_rule_id,
                provenance_id = excluded.provenance_id,
                source_updated_at = excluded.source_updated_at,
                selected_at = excluded.selected_at
        """, row)

    print("\nCURRENT GOLDEN ATTRIBUTES")

    rows = conn.execute("""
        SELECT
            golden_supplier_id,
            attribute_name,
            current_value,
            source_system_code,
            selected_at
        FROM supplier_golden_attribute
    """).fetchall()

    for row in rows:
        print(row)

    print("\nCANDIDATE DECISION HISTORY")

    history = conn.execute("""
        SELECT
            p.source_system_code,
            p.candidate_value_snapshot,
            p.source_approval_status,
            p.decision_status,
            a.rule_status,
            p.decision_reason
        FROM mdm_attribute_provenance p
        JOIN mdm_attribute_authority_ref a
          ON p.authority_rule_id = a.authority_rule_id
        WHERE p.golden_supplier_id = 'SUP10001'
        ORDER BY p.provenance_id
    """).fetchall()

    for row in history:
        print(row)

    violations = conn.execute("""
        SELECT COUNT(*)
        FROM mdm_attribute_provenance p
        JOIN mdm_attribute_authority_ref a
          ON p.authority_rule_id = a.authority_rule_id
        WHERE p.is_current = 1
          AND (
              p.decision_status != 'SELECTED'
              OR p.source_approval_status != 'APPROVED'
              OR p.validation_status != 'PASSED'
              OR a.rule_status != 'APPROVED'
          )
    """).fetchone()[0]

    print("\nSelected-value policy violations:", violations)

print("\nGolden attribute materialisation complete.")
