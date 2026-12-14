# Checkpoint 2: Document flow and validate Bronze

This checkpoint turns the source inventory into a traceable data flow before transformation work begins. The pipeline diagram is at `diagrams/supplier_medallion_architecture.md`; the inventory is `labs/01-discovery/01-source-inventory.csv`.

## Proposed source-to-Bronze flow

| Source | Candidate objects | Landing/Bronze target | Ingestion decision to confirm |
|---|---|---|---|
| SAP ERP instance 1 | Supplier and AP document extracts | `bronze.sap_erp_1_supplier_activity` | Confirm extract/API, CDC support, keys, update/delete semantics, cadence |
| SAP ERP instance 2 | Supplier and AP document extracts | `bronze.sap_erp_2_supplier_activity` | Confirm whether schema and identifiers match instance 1 |
| Procurement platform | Supplier and purchase order extracts | `bronze.procurement_supplier_activity` | Two-hour figure currently refers to report refresh, not proven ingestion cadence |
| Finance/AP | Supplier and invoice/payment extracts | `bronze.finance_ap_supplier_activity` | Confirm daily availability and weekly reconciliation meaning |
| Maintenance/assets | Supplier references and work-order extracts | `bronze.maintenance_supplier_activity` | Confirm whether daily describes availability or report refresh |
| Legacy registration | Supplier registration extract | `bronze.legacy_supplier` | Confirm it is active and whether its identifiers remain useful |

The table names above are proposed logical names. Exact object names and ingestion mechanics remain unknown until discovery is complete. Preserve each source independently in Bronze so source differences remain visible.

## Bronze contract

For every landed record, retain source business fields without business cleansing and add operational metadata: source system, source object/file, source primary key, source update or event timestamp when available, ingestion timestamp, batch/run ID, and a deterministic record hash. Preserve the original payload or source fields so a downstream issue can be traced back to what arrived. Do not merge supplier identities or apply MDM survivorship in Bronze.

## Validation checklist

1. Confirm the expected source object and schema; log schema drift rather than silently dropping fields.
2. Compare extracted and landed row counts per source object and run. Explain every difference.
3. Check required source key and ingestion metadata for nulls.
4. Check duplicate source keys within a batch; distinguish valid repeated events from duplicate delivery.
5. Recompute hashes for a sample and confirm repeated unchanged deliveries are identifiable.
6. Record rejected or malformed rows and their reason; do not discard them without an audit trail.
7. Confirm rerunning the same batch follows the documented idempotency behavior.

Run the SQLite prototype's checks with `labs/02-medallion/sql/bronze_validation.sql` after running `python src/run_medallion_pipeline.py`. The prototype is intentionally smaller than the proposed source flow and currently represents a single document-level sample batch.

## Validation evidence log

| Run ID | Source/object | Extract count | Bronze count | Null keys | Duplicate keys | Outcome / evidence link |
|---|---|---:|---:|---:|---:|---|
| TODO | Synthetic SQLite sample | TODO | TODO | TODO | TODO | TODO |
