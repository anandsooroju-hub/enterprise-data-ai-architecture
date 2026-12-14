# Course companion: Build a Modern Data Warehouse

This repository is the practical project notebook for the LinkedIn Learning course [Build a Modern Data Warehouse: An End-to-End Project](https://www.linkedin.com/learning/build-a-modern-data-warehouse-an-end-to-end-project/document-data-flow-and-validate-bronze). Keep the learning project tied to the fictional energy enterprise and supplier/procurement domain already established here.

The LinkedIn lesson page requires a learner session, so the exact lesson list and any instructor-specific implementation details are not mirrored here. Use the course videos as the source for those details; use this project to record decisions, reproduce the concepts in this scenario, and keep evidence of each checkpoint.

## Project sequence

| Course stage | Project checkpoint | Evidence in this repository |
|---|---|---|
| Understand the business and sources | Confirm warehouse questions, source ownership and refresh needs | `labs/01-discovery/` and `labs/02-medallion/01-project-scope.md` |
| Design/document data flow | Trace each source through landing and Bronze, with keys and metadata | `labs/02-medallion/02-data-flow-and-bronze-validation.md`; `diagrams/supplier_medallion_architecture.md` |
| Build and validate Bronze | Preserve source-shaped observations, then reconcile counts and required metadata | Bronze SQL checks in `labs/02-medallion/sql/` and current runnable prototype in `src/run_medallion_pipeline.py` |
| Clean, integrate and validate Silver | Standardize, resolve source identity through MDM, record rejects and quality outcomes | Next checkpoint: `labs/02-medallion/03-silver.md` |
| Model and validate Gold | Define business grain, dimensions, facts and measures; test totals | Next checkpoint: `labs/02-medallion/04-gold.md` |
| Present analytical outcomes | Query the model and record business insights/consumption requirements | `labs/02-medallion/05-analytics.md` |

## How to use this companion

For each course section, first capture the concept and the instructor's implementation choices in your own notes. Then complete the matching checkpoint using this project's supplier scenario. Keep three items together: the design decision, the SQL or code, and the validation evidence. Mark facts, assumptions, unknowns and decisions explicitly, following the repository working rule.

The current implementation is a learning prototype using Python and SQLite. If the course uses a different engine or language, preserve the layer responsibilities and document the translation; do not assume SQL syntax or platform behavior is interchangeable.
