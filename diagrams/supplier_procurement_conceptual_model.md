# Supplier and Procurement Conceptual Data Model

## Business context and scope

This conceptual model describes supplier locations and their roles, purchase orders, and shipment-based fulfilment. It provides a shared business vocabulary and makes the principal relationships and cardinalities explicit for enterprise data architecture review.

The model covers:

- A supplier operating supplier sites and defining the site roles it uses.
- Purchase orders belonging to suppliers and containing purchase order lines.
- Shipments originating at supplier sites and containing shipment lines.
- Shipment lines representing fulfilment of purchase order lines.

This is a conceptual model. It does not define attributes, identifiers, keys, physical storage, source-system ownership, or implementation technology. The stated design decisions are treated as approved for this model; unresolved semantics are listed for business validation.

## Entity definitions

| Entity | Business definition |
|---|---|
| **SUPPLIER** | A business party that provides goods or services and operates one or more supplier sites. A supplier is associated with its own site-role definitions and with purchase orders. |
| **SUPPLIER SITE** | A location associated with exactly one supplier. A site may be assigned multiple roles defined by that supplier and may be the origin of shipments. |
| **SITE ROLE** | A role definition established independently by a supplier to describe a function a supplier site can perform. The same role definition can be assigned to multiple sites belonging to that supplier. |
| **SITE_ROLE_ASSIGNMENT** | An associative entity that records the assignment of one supplier-defined site role to one supplier site. It resolves the many-to-many relationship between supplier sites and site roles. |
| **PURCHASE ORDER** | A procurement commitment associated with exactly one supplier. It contains one or more purchase order lines and may be fulfilled through shipments. |
| **PURCHASE ORDER LINE** | A line-level component of exactly one purchase order and a unit of fulfilment reference for shipment lines. One purchase order line may be fulfilled by multiple shipment lines. |
| **SHIPMENT** | A consignment that originates from exactly one supplier site. A shipment contains one or more shipment lines. |
| **SHIPMENT LINE** | A line-level component of exactly one shipment that represents fulfilment of a purchase order line. A purchase order line may be referenced by multiple shipment lines. |

## Mermaid ER diagram

```mermaid
erDiagram
    SUPPLIER ||--|{ SUPPLIER_SITE : operates
    SUPPLIER ||--o{ SITE_ROLE : defines
    SUPPLIER_SITE ||--|{ SITE_ROLE_ASSIGNMENT : has
    SITE_ROLE ||--o{ SITE_ROLE_ASSIGNMENT : assigned_through

    SUPPLIER ||--o{ PURCHASE_ORDER : receives
    PURCHASE_ORDER ||--|{ PURCHASE_ORDER_LINE : contains

    SUPPLIER_SITE ||--o{ SHIPMENT : originates
    SHIPMENT ||--|{ SHIPMENT_LINE : contains
    PURCHASE_ORDER_LINE ||--o{ SHIPMENT_LINE : fulfilled_by

    PURCHASE_ORDER }o..o{ SHIPMENT : fulfilled_through_lines
```

The final relationship is a conceptual summary: purchase-order-to-shipment fulfilment is represented by the shipment lines’ references to purchase order lines. It does not assert a separate direct data relationship between purchase orders and shipments. Whether a shipment can contain lines for multiple purchase orders or suppliers remains open for validation.

## Relationship and cardinality register

Cardinalities describe participation in the business relationship. “Many” has no assumed upper bound. Optionality is shown explicitly where the approved decisions do not require an instance to participate.

| Relationship | Cardinality | Interpretation |
|---|---|---|
| SUPPLIER operates SUPPLIER_SITE | One supplier to one or more sites; each site belongs to exactly one supplier. | A supplier with at least one site is in scope. |
| SUPPLIER defines SITE_ROLE | One supplier to zero or more role definitions; each role definition is defined by one supplier. | Role definitions are supplier-specific; identically named roles across suppliers are not presumed to be the same definition. Whether every supplier must define at least one role requires validation. |
| SUPPLIER_SITE has SITE_ROLE_ASSIGNMENT | One site to zero or more assignments; each assignment refers to exactly one site. | A site may have multiple roles; the approved decisions do not require every site to have a role. |
| SITE_ROLE is assigned through SITE_ROLE_ASSIGNMENT | One role to zero or more assignments; each assignment refers to exactly one role. | A supplier’s role can be assigned to multiple of that supplier’s sites. Cross-supplier assignment is not allowed by the supplier-specific role definition. |
| SUPPLIER receives PURCHASE_ORDER | One supplier to zero or more purchase orders; each purchase order belongs to exactly one supplier. | A supplier may have no purchase orders in the relevant scope. |
| PURCHASE_ORDER contains PURCHASE_ORDER_LINE | One purchase order to one or more lines; each line belongs to exactly one purchase order. | An order cannot be represented without at least one line. |
| SUPPLIER_SITE originates SHIPMENT | One site to zero or more shipments; each shipment originates from exactly one supplier site. | A site may originate no shipments in the relevant scope. |
| SHIPMENT contains SHIPMENT_LINE | One shipment to one or more lines; each line belongs to exactly one shipment. | A shipment cannot be represented without at least one line. |
| PURCHASE_ORDER_LINE is fulfilled by SHIPMENT_LINE | One purchase order line to zero or more shipment lines; each shipment line fulfils exactly one purchase order line. | Zero lines permits an unfulfilled or not-yet-fulfilled order line. Partial fulfilment and multiple fulfilment events are represented through multiple shipment lines. The one-line-to-one-order-line interpretation should be validated. |
| PURCHASE_ORDER is fulfilled through SHIPMENT | One purchase order may be fulfilled through zero or more shipments; a shipment may be associated with one or more purchase orders through its shipment lines. | This is derived through shipment lines, not a separately modelled direct relationship. Whether a shipment may span multiple purchase orders is open for validation. |

## Business rules and modelling assumptions

### Approved design rules represented

1. A supplier operates multiple supplier sites, and each supplier site belongs to exactly one supplier.
2. Site roles are defined independently by each supplier. A supplier site can have multiple site roles, and a role can be assigned to multiple sites belonging to that supplier.
3. `SITE_ROLE_ASSIGNMENT` is the associative entity between `SUPPLIER_SITE` and `SITE_ROLE`.
4. Each purchase order belongs to one supplier and contains one or more purchase order lines.
5. A purchase order can be fulfilled through multiple shipments.
6. Each shipment originates from exactly one supplier site and contains one or more shipment lines.
7. A purchase order line can be fulfilled through multiple shipment lines.

### Assumptions used to make the conceptual relationships readable

- Each `SITE_ROLE` definition belongs to one supplier. This follows from roles being defined independently by each supplier; the business should confirm the intended ownership boundary.
- Each `SITE_ROLE_ASSIGNMENT` connects one site to one role. A role assignment is therefore supplier-consistent when the site and role belong to the same supplier.
- Each `SHIPMENT_LINE` fulfils one `PURCHASE_ORDER_LINE`. This gives the stated line-level fulfilment relationship a clear direction and cardinality; it requires business confirmation.
- Purchase orders and shipments are associated through their lines. The diagram’s summary relationship does not imply a separate order-to-shipment link.
- Zero participation is allowed for suppliers without current orders, sites without current shipments or role assignments, roles not currently assigned, and order lines not yet fulfilled. The approved decisions do not define lifecycle states or historical scope.
- “Multiple” means one or more where the approved decision explicitly requires a minimum; otherwise the relationship register shows the minimum as optional and flags uncertain minima for validation.

## Open questions and items requiring business validation

1. Must every supplier define at least one site role, or can a supplier exist before defining roles?
2. Must every supplier site have at least one role? Can a role assignment be ended, replaced, or retained historically?
3. What makes two site-role definitions equivalent across suppliers, if anything? Are role names or meanings governed by a shared enterprise vocabulary?
4. Can one shipment contain shipment lines for purchase orders belonging to different suppliers? If not, should shipment-to-purchase-order supplier consistency be an explicit business rule?
5. Does every shipment line refer to exactly one purchase order line, or are split allocations, substitutions, or combined lines permitted?
6. Can a purchase order line be fulfilled by multiple shipments over time, including partial quantities, and how are cancellations, returns, and corrections represented?
7. Can one purchase order be fulfilled from multiple supplier sites? The model allows this through shipments but business policy should confirm it.
8. Are supplier sites always owned and operated by the supplier, or can a site represent a third-party fulfiller or logistics location?
9. What constitutes a shipment in the business process: dispatch, carrier consignment, delivery, or another milestone? The model intentionally does not add transport or receipt entities.
10. Are purchase orders and shipments in scope only after approval or dispatch, or should drafts, cancelled records, and historical records also be represented?

These answers should be recorded as business decisions before the conceptual model is extended into a logical model.
