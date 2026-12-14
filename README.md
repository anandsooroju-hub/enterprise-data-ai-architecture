<<<<<<< HEAD
# Enterprise Data & AI Architecture Lab

A practical, evolving architecture project built around a fictional energy enterprise. The objective is to practise the full architect workflow: discover business needs, assess the current state, design a target architecture, validate decisions with working prototypes, and plan production delivery.

## Working principles

1. Business problem before technology selection.
2. Evidence before assumptions. Record unknowns explicitly.
3. Separate authoritative systems, integration services, analytical platforms and AI services.
4. Prefer the simplest design that meets measurable business and non-functional requirements.
5. Every important architecture choice gets a rationale, alternatives, risks and consequences.
6. AI is introduced only when it has a clear role and suitable controls.
7. Never use real confidential employer or supplier data in this learning project.

## Tooling approach

Start with Python 3.10+ and VS Code. Lab 01 uses only the Python standard library and SQLite. Add dependencies only when a lab requires them.

## Project layout

```text
enterprise-data-ai-architecture/
├── adrs/                 # Architecture Decision Records
├── data/                 # Synthetic data only
├── diagrams/             # Mermaid architecture diagrams
├── docs/                 # Programme map and templates
├── labs/                 # Guided practical labs
├── sql/                  # DDL and queries
├── src/                  # Python implementation
└── tests/                # Automated checks
```

## Current learning session

Start with `labs/01-discovery/01-source-discovery-notes.md`, then complete `labs/01-discovery/discovery-exercise.md`. The seeded source inventory is `labs/01-discovery/01-source-inventory.csv`. Run `python src/validate_source_inventory.py` from this project root. The validation script intentionally reports missing discovery facts as warnings, not errors.

All organisation names, source systems and data used in the scenario are fictional and do not represent any real company's internal systems or architecture.

## Medallion warehouse lab

Lab 02 builds on the fictional supplier/procurement scenario with a runnable Bronze → Silver → Gold warehouse prototype. See [`labs/02-medallion/README.md`](labs/02-medallion/README.md) for the run command, table design, example query and exercises, and [`diagrams/supplier_medallion_architecture.md`](diagrams/supplier_medallion_architecture.md) for the target data flow. It uses Python's standard library and SQLite; no extra packages are required.

To follow the LinkedIn Learning course alongside this project, start with [`docs/course-companion.md`](docs/course-companion.md), then complete Lab 02's checkpoints in order. The first build checkpoint covers documenting data flow and validating Bronze.
=======
# sql-data-warehouse-project
sql-data-warehouse-project
>>>>>>> d1e729107e4b3a9249501f3c654571a243451c8c
