# Lab 02: Supplier procurement medallion warehouse

This lab is organized as a course companion for an end-to-end warehouse build. Work through the project checkpoints in sequence: scope, document data flow and validate Bronze, then develop Silver, Gold and analytics. The implementation uses Python's standard library and SQLite so you can inspect the current example locally.

## Learning checkpoints

1. [Set project scope](01-project-scope.md)
2. [Document data flow and validate Bronze](02-data-flow-and-bronze-validation.md) — includes [Bronze SQL checks](sql/bronze_validation.sql)
3. [Design Silver](03-silver.md)
4. [Design Gold](04-gold.md)
5. [Plan analytics](05-analytics.md)

## Run it

From the repository root:

```powershell
python src/run_medallion_pipeline.py
```

This creates `data/medallion_warehouse.db` and prints row counts. The inputs are synthetic examples embedded in the pipeline. Pass `--db path/to/file.db` to use a different location.

## Layers

| Layer | Table | Purpose |
|---|---|---|
| Bronze | `bronze_supplier_activity` | Source-shaped rows, source identifiers and ingestion timestamp retained. |
| Silver | `silver_supplier_activity` | Trimmed and normalized fields, with a basic quality status. |
| Gold | `dim_supplier`, `dim_date`, `fact_supplier_activity` | A small star schema for supplier activity and spend analysis. |

Example Gold query:

```sql
SELECT s.supplier_name, d.year, d.month, SUM(f.amount) AS spend, f.currency
FROM fact_supplier_activity f
JOIN dim_supplier s USING (supplier_key)
JOIN dim_date d USING (date_key)
GROUP BY s.supplier_name, d.year, d.month, f.currency
ORDER BY spend DESC;
```

## Design choices and limits

- Bronze preserves the source identifier and raw name; ingestion time is metadata. This demo replaces its batch on rerun rather than implementing immutable, partitioned history.
- Silver standardizes whitespace, currency and status and flags negative amounts or blank identifiers. Extend this with schema checks, deduplication, referential checks and quarantine handling.
- Gold is a dimensional model with one row per supplier document. `amount` is the recorded document amount, not necessarily recognized spend; statuses include non-final states.
- The demo uses each source supplier ID as its conformed supplier ID. In a real design, resolve cross-system identities through the existing MDM golden record and carry source-to-golden mappings with provenance.
- This local SQLite lab demonstrates layer responsibilities. Production would need orchestration, incremental change capture, schema evolution, access controls, lineage, observability, recovery and a warehouse/lakehouse platform sized to requirements.
- The end-to-end script is a starter prototype, not yet a faithful implementation of every checkpoint. The documentation intentionally records target design separately from implemented behavior.

## Exercises

1. Add an invalid row and route it to a Silver reject table rather than loading it to Gold.
2. Add an incremental watermark and prove reruns do not duplicate a document.
3. Map both SAP records for ABC Industrial to one MDM golden supplier key while preserving source IDs.
4. Add a monthly supplier spend mart and define which statuses count as spend.
