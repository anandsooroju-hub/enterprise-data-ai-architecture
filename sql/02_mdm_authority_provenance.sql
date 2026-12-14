
PRAGMA foreign_keys = ON;

-- 1. Enterprise supplier identity
CREATE TABLE IF NOT EXISTS supplier_golden_record (
    golden_supplier_id TEXT PRIMARY KEY,
    record_status TEXT NOT NULL
        CHECK (record_status IN ('ACTIVE', 'INACTIVE', 'UNDER_REVIEW')),
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
);

-- 2. Attribute-level authority policy
CREATE TABLE IF NOT EXISTS mdm_attribute_authority_ref (
    authority_rule_id INTEGER PRIMARY KEY,
    entity_type TEXT NOT NULL,
    attribute_name TEXT NOT NULL,
    source_system_code TEXT NOT NULL,
    precedence INTEGER NOT NULL DEFAULT 1
        CHECK (precedence >= 1),
    required_approval_status TEXT NOT NULL
        CHECK (required_approval_status IN ('APPROVED', 'NOT_REQUIRED')),
    validation_rule_code TEXT NOT NULL,
    conflict_action TEXT NOT NULL
        CHECK (conflict_action IN (
            'RETAIN_CURRENT',
            'STEWARD_REVIEW',
            'REJECT_CANDIDATE'
        )),
    effective_from TEXT NOT NULL,
    effective_to TEXT,
    rule_version INTEGER NOT NULL,
    rule_status TEXT NOT NULL
        CHECK (rule_status IN ('DRAFT', 'APPROVED', 'RETIRED')),
    approved_by TEXT,
    approved_at TEXT,

    CHECK (effective_to IS NULL OR effective_to > effective_from),

    UNIQUE (
        entity_type,
        attribute_name,
        source_system_code,
        rule_version
    )
);

-- 3. Attribute decision and provenance history
CREATE TABLE IF NOT EXISTS mdm_attribute_provenance (
    provenance_id INTEGER PRIMARY KEY AUTOINCREMENT,
    golden_supplier_id TEXT NOT NULL,
    attribute_name TEXT NOT NULL,
    source_system_code TEXT NOT NULL,
    source_record_id TEXT NOT NULL,
    source_event_id TEXT NOT NULL,
    source_updated_at TEXT,
    ingested_at TEXT NOT NULL,
    candidate_value_snapshot TEXT,
    authority_rule_id INTEGER NOT NULL,
    source_approval_status TEXT NOT NULL
        CHECK (source_approval_status IN (
            'PENDING', 'APPROVED', 'REJECTED', 'NOT_REQUIRED'
        )),
    validation_status TEXT NOT NULL
        CHECK (validation_status IN (
            'NOT_RUN', 'PASSED', 'FAILED'
        )),
    decision_status TEXT NOT NULL
        CHECK (decision_status IN (
            'SELECTED', 'PENDING', 'REJECTED', 'SUPERSEDED'
        )),
    decision_reason TEXT NOT NULL,
    evaluated_at TEXT NOT NULL,
    selected_at TEXT,
    is_current INTEGER NOT NULL DEFAULT 0
        CHECK (is_current IN (0, 1)),

    FOREIGN KEY (golden_supplier_id)
        REFERENCES supplier_golden_record(golden_supplier_id),

    FOREIGN KEY (authority_rule_id)
        REFERENCES mdm_attribute_authority_ref(authority_rule_id),

    CHECK (
        (is_current = 1 AND decision_status = 'SELECTED'
            AND selected_at IS NOT NULL)
        OR is_current = 0
    ),

    UNIQUE (
        golden_supplier_id,
        attribute_name,
        source_system_code,
        source_event_id
    )
);

-- A supplier attribute can have only one current selected value.
CREATE UNIQUE INDEX IF NOT EXISTS ux_mdm_current_attribute
ON mdm_attribute_provenance (
    golden_supplier_id,
    attribute_name
)
WHERE is_current = 1;
