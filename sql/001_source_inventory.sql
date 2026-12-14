-- Lab 01.1: minimal SQLite structure for source-system discovery.
-- Run with: python -c "import sqlite3; c=sqlite3.connect('lab01.db'); c.executescript(open('sql/001_source_inventory.sql').read()); c.close()"
CREATE TABLE IF NOT EXISTS source_inventory (
    source_id TEXT PRIMARY KEY,
    source_name TEXT NOT NULL,
    business_domain TEXT NOT NULL,
    source_system_type TEXT,
    supplier_data_role TEXT NOT NULL,
    source_of_truth_status TEXT NOT NULL,
    source_change_frequency TEXT NOT NULL,
    current_ingestion_pattern TEXT NOT NULL,
    current_ingestion_frequency TEXT NOT NULL,
    report_refresh_frequency TEXT NOT NULL,
    system_owner TEXT,
    data_classification TEXT,
    evidence_status TEXT NOT NULL,
    notes TEXT
);
