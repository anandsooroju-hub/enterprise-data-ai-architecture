# Lab 01.1 — Source-system discovery and data freshness

## Learning outcome

By the end of this lab, you should be able to distinguish source change frequency, ingestion frequency, processing latency and consumer/report refresh; capture evidence and unknowns; and recommend an integration pattern only after the business freshness requirement is known.

## Fictional case facts (confirmed for this exercise)

- The organisation has four business units.
- Supplier-related information is spread across six systems: two SAP ERP instances, one procurement platform, one finance/AP system, one maintenance/asset-management system and one legacy supplier-registration database.
- Procurement reports refresh approximately every two hours.
- Finance reporting is generally daily; formal reconciliation is weekly.
- Maintenance supplier information is typically refreshed daily.
- Most enterprise reports are scheduled overnight, and some teams use manual Excel reconciliation.
- The sponsor has not confirmed source update rates, ingestion mechanisms, exact owners, system-of-record authority, volumes, interface capabilities or formal freshness SLAs.

These are scenario facts, not claims about any real organisation.

## The four clocks an architect must separate

1. **Source change time:** when a business event is committed in the source (for example, a supplier address is changed).
2. **Ingestion time:** when the enterprise data platform receives that change.
3. **Processing and publish time:** when validation, matching, transformation and publication finish.
4. **Consumer refresh/availability time:** when a report, API or application can actually use the updated value.

A report refreshing every two hours does not prove that source data is extracted every two hours. Likewise, a five-minute ingestion schedule does not guarantee that the dashboard exposes data within five minutes.

A useful end-to-end freshness measure is:

`consumer_available_at - source_commit_at`

Measure this over many events and report percentiles (for example p50, p95 and p99), not just an average. The business must define the required service level and which events/data are in scope.

## Integration patterns: selection guide

| Pattern | Good fit | Main design concerns |
|---|---|---|
| Scheduled batch/file | Daily or periodic workloads; legacy sources; predictable volume | Schedule windows, late files, control totals, replay, duplicate files |
| Micro-batch | Minutes-level freshness where continuous streaming is not justified | Polling load, overlapping windows, watermarking, late-arriving changes |
| CDC | Capturing committed database changes with low latency | Log access, ordering, deletes, schema changes, recovery and source impact |
| API / webhook | System-supported service contracts or event notifications | Rate limits, pagination, retries, idempotency, authentication, versioning |
| Event streaming | Multiple consumers, high event volume, low-latency distribution | Partition keys, ordering scope, schema governance, replay, operations and cost |

These patterns are not interchangeable labels. A scheduler such as cron starts work; it does not define the data contract, reliability, transformation or recovery design. An orchestrator adds workflow dependencies, retries, state, monitoring and operational controls.

## Worked architectural reasoning

Known: procurement reports are refreshed about every two hours.

Not known: whether the procurement application changes continuously, whether data is extracted every two hours, whether a central pipeline runs more frequently, or whether the report refresh is the bottleneck.

Therefore, the correct next step is not "implement streaming." First trace one representative supplier update end-to-end and capture timestamps at source commit, extraction/receipt, processing completion and consumer availability. Then compare observed freshness with the business requirement.

## Guided exercise

Choose one business event: `Supplier bank account updated`.

Write down:

- Who performs the update and in which source system?
- Which system is authoritative for that attribute?
- Does the event need immediate action, same-day visibility or periodic reporting?
- What is the maximum acceptable end-to-end delay, and who owns that SLA?
- What happens if the interface is unavailable for 30 minutes?
- How will duplicates, out-of-order changes and rejected records be handled?
- Which downstream consumers need the event (finance, procurement, analytics, AI use case)?

Do not assume every supplier attribute has the same authoritative source or freshness requirement.

## Hands-on task

1. Review `01-source-inventory.csv`.
2. Keep facts, assumptions and unknowns separate. Add evidence and owner details only when supported by the scenario or clearly label them as hypotheses.
3. Run `python src/validate_source_inventory.py` from the project root.
4. Add one additional column or field only when you can explain how it influences an architecture decision.
5. Complete the questions in `discovery-exercise.md` before proposing technology.

## Completion test

You are ready to move on when you can explain, without conflating them:

- how often data changes at source;
- how often it is ingested;
- how long processing takes;
- when consumers see it;
- what freshness the business actually requires.
