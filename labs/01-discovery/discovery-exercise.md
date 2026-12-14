# Lab 01.1 — Your working sheet

Fill this in during the exercise. Use `Unknown` when evidence is missing. Do not guess.

## A. Choose one business event

Event: `Supplier bank account updated`

1. Which source system receives the update?
2. Who owns the process and the data?
3. Which system is authoritative for the bank-account attribute?
4. Which consumers need the change?

## B. Define the freshness requirement

5. What business decision or action depends on this update?
6. What is the acceptable end-to-end delay? State the business reason, not just a technology preference.
7. Is the requirement different for operational action, dashboard visibility and historical reporting?
8. Who approves the freshness SLA?

## C. Trace the current path

9. What timestamp can be captured at source commit?
10. What is the current ingestion mechanism and schedule?
11. Where do validation, matching and transformations happen?
12. When can each consumer see the change?
13. Which stage is the actual bottleneck? What evidence proves it?

## D. Design for failure

14. What happens during a 30-minute source or network outage?
15. How are duplicate and out-of-order updates handled?
16. How are deletes, rejected records and replay handled?
17. How do operations teams know the freshness SLA has been breached?

## E. Your provisional recommendation

- Recommended pattern:
- Why it fits the measured requirement:
- Alternatives considered:
- Main risks and controls:
- Open questions before approval:

## F. Evidence classification

For every material statement, mark one:

- `FACT` — directly confirmed by a reliable source.
- `ASSUMPTION` — temporarily believed, pending validation.
- `UNKNOWN` — evidence not yet available.
- `DECISION` — an approved choice with rationale and owner.
