# Checkpoint 3: Silver layer (planned)

Use the source-to-target rules below as the working design, then update them as course concepts and scenario decisions become clear.

- Standardize data types, whitespace, codes and dates while preserving Bronze unchanged.
- Validate required fields, amounts, dates, and reference values. Store rejects with reason and source lineage.
- Deduplicate according to documented event/update semantics, not by an arbitrary row choice.
- Integrate source supplier IDs using approved MDM crosswalks and preserve the original IDs.
- Keep change history when business questions require it; document whether each entity is current-state or historical.
- Reconcile row counts and key business totals back to Bronze/source extracts.

Do not treat the prototype's `trim` and `upper` operations as a complete Silver quality design.
