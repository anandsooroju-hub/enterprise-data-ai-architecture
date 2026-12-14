
-- 1. Create the enterprise supplier
INSERT OR IGNORE INTO supplier_golden_record
VALUES (
    'SUP10001',
    'ACTIVE',
    '2026-12-01T09:00:00',
    '2026-12-03T09:00:00'
);

-- 2. Authority rule: SAP owns legal name
INSERT OR IGNORE INTO mdm_attribute_authority_ref
VALUES (
    1001,
    'SUPPLIER',
    'LEGAL_NAME',
    'SAP_ERP_1',
    1,
    'APPROVED',
    'LEGAL_NAME_CHECK_V1',
    'RETAIN_CURRENT',
    '2026-01-01',
    NULL,
    1,
    'APPROVED',
    'Data Governance Council',
    '2026-11-01T10:00:00'
);

-- 3. Procurement candidate rule is still a draft
INSERT OR IGNORE INTO mdm_attribute_authority_ref
VALUES (
    1002,
    'SUPPLIER',
    'LEGAL_NAME',
    'PROCUREMENT',
    2,
    'APPROVED',
    'LEGAL_NAME_CHECK_V1',
    'RETAIN_CURRENT',
    '2026-01-01',
    NULL,
    1,
    'DRAFT',
    NULL,
    NULL
);

-- 4. Existing approved SAP value
INSERT OR IGNORE INTO mdm_attribute_provenance (
    provenance_id,
    golden_supplier_id,
    attribute_name,
    source_system_code,
    source_record_id,
    source_event_id,
    source_updated_at,
    ingested_at,
    candidate_value_snapshot,
    authority_rule_id,
    source_approval_status,
    validation_status,
    decision_status,
    decision_reason,
    evaluated_at,
    selected_at,
    is_current
)
VALUES (
    1,
    'SUP10001',
    'LEGAL_NAME',
    'SAP_ERP_1',
    'S1001',
    'SAP-EVT-1001',
    '2026-12-01T09:00:00',
    '2026-12-01T09:15:00',
    'ABC Industrial Ltd',
    1001,
    'APPROVED',
    'PASSED',
    'SELECTED',
    'Selected under approved SAP authority rule.',
    '2026-12-01T09:16:00',
    '2026-12-01T09:16:00',
    1
);

-- 5. More recent Procurement candidate
INSERT OR IGNORE INTO mdm_attribute_provenance (
    provenance_id,
    golden_supplier_id,
    attribute_name,
    source_system_code,
    source_record_id,
    source_event_id,
    source_updated_at,
    ingested_at,
    candidate_value_snapshot,
    authority_rule_id,
    source_approval_status,
    validation_status,
    decision_status,
    decision_reason,
    evaluated_at,
    selected_at,
    is_current
)
VALUES (
    2,
    'SUP10001',
    'LEGAL_NAME',
    'PROCUREMENT',
    'P443',
    'PROC-EVT-9002',
    '2026-12-03T08:40:00',
    '2026-12-03T08:45:00',
    'ABC Industrial Services Ltd',
    1002,
    'PENDING',
    'PASSED',
    'PENDING',
    'Not selected: authority rule is DRAFT and approval is pending.',
    '2026-12-03T08:46:00',
    NULL,
    0
);
