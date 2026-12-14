# Supplier medallion data flow

```mermaid
flowchart LR
  SAP1[SAP ERP 1] --> B[Bronze: source-shaped activity]
  SAP2[SAP ERP 2] --> B
  PROC[Procurement platform] --> B
  AP[Finance and AP] --> B
  B --> S[Silver: conformed and quality checked]
  MDM[Supplier MDM golden record] -. identity mapping .-> S
  S --> G[Gold: supplier and date dimensions + activity fact]
  G --> BI[Spend and supplier reporting]
  S -. invalid records .-> Q[Quarantine / steward review]
```

The dotted MDM and quarantine paths are target design elements; the SQLite lab currently uses source IDs directly and only labels quality status.
