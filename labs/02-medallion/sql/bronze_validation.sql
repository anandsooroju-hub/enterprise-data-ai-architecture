-- Bronze layer validation checks for the SQLite demonstration.
-- Execute after src/run_medallion_pipeline.py against data/medallion_warehouse.db.

-- 1. Total landed records.
SELECT COUNT(*) AS bronze_row_count FROM bronze_supplier_activity;

-- 2. Required source keys and lineage timestamp.
SELECT COUNT(*) AS invalid_required_metadata
FROM bronze_supplier_activity
WHERE source_system IS NULL OR trim(source_system) = ''
   OR source_supplier_id IS NULL OR trim(source_supplier_id) = ''
   OR document_id IS NULL OR trim(document_id) = ''
   OR ingested_at IS NULL;

-- 3. Duplicate source document keys (expected zero in this sample table).
SELECT source_system, document_id, COUNT(*) AS copies
FROM bronze_supplier_activity
GROUP BY source_system, document_id
HAVING COUNT(*) > 1;

-- 4. Source-level counts for reconciliation.
SELECT source_system, COUNT(*) AS landed_rows
FROM bronze_supplier_activity
GROUP BY source_system
ORDER BY source_system;

-- 5. Rows and values as landed. Review against the synthetic source batch.
SELECT source_system, source_supplier_id, supplier_name_raw, document_id,
       activity_date, amount, currency, source_status, ingested_at
FROM bronze_supplier_activity
ORDER BY source_system, document_id;
