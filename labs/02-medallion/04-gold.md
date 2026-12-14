# Checkpoint 4: Gold layer (planned)

Start with the business questions in `01-project-scope.md` and declare the grain before creating facts or dimensions.

Initial candidate model: `fact_supplier_document` at one row per source document line, `dim_supplier` keyed by the MDM golden supplier ID, `dim_date`, `dim_source_system`, and possibly `dim_payment_status`. Confirm whether invoice, payment, and purchase order events belong in separate facts. Define spend measures and status filters with the business before aggregating.

Validate uniqueness at the declared grain, foreign-key coverage, totals by source and period, and reconciliation to Silver. Keep business definitions alongside the model.
