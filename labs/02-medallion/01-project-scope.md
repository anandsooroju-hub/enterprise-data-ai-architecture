# Checkpoint 1: Warehouse scope

## Business questions to validate

- What is the monthly invoiced amount by supplier and ERP instance?
- Which suppliers have open invoices, and how old are those invoices?
- How do procurement commitments compare with finance invoices?
- Which cross-system supplier records represent the same enterprise supplier?

These are candidate questions, not confirmed business requirements. Validate definitions, audience, and refresh expectations with the fictional stakeholders before treating them as facts.

## Initial scope

- Domain: supplier and procurement activity for the fictional energy enterprise.
- Sources under consideration: two SAP ERP instances, procurement management, finance/AP, maintenance/asset management, and the legacy supplier registration database.
- Initial vertical slice: SAP ERP and finance/AP supplier documents, then extend to procurement.
- Gold grain proposal: one row per source document line. The existing demo uses one row per source document because its sample inputs have no line-level detail.
- Identity: use enterprise MDM golden supplier identifiers after the MDM mapping is confirmed; source supplier IDs remain available for lineage.

## Decisions and open questions

Record additions in the ADRs and discovery log. Confirm whether amounts are invoice, payment, purchase order, or recognized spend; currencies and conversion policy; late-arriving updates; source deletion behavior; history retention; and target refresh SLA.
