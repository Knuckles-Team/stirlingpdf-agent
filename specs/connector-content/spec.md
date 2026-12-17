# CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT — The connector serves its packaged content

Owner: stirlingpdf-agent. Cross-repo IDs: `SCION-CONNECTOR-CONTROL-R071`, `SCION-CONNECTOR-CONTROL-R073`.

## Purpose and user stories

The `stirlingpdf-mcp` server serves its packaged skills, prompts and ontology to any client, with no wiring of its own.

## Delivery mapping

Component: stirlingpdf-agent connector
Part: conn.business.stirlingpdf-agent — stirlingpdf-agent

Code: ../../stirlingpdf_agent/__init__.py

## Why a new spec

Searched `specs/` of `stirlingpdf-agent` with `git grep` for the terms of this spec. No other spec of this repository owns the capability, so this spec owns it.

## User Scenarios & Testing

### User Story 1 - Default content (Priority: P1)

The fleet operator and the engine rely on this behaviour of `stirlingpdf-agent`: `pyproject.toml` declares `stirlingpdf-mcp` as the single `scion_sdk.connector` entry point. It is proven independently of the other stories.

**Acceptance Scenarios**:

1. **Given** the `stirlingpdf-agent` connector built from the default branch, **When** `tests/test_default_content_surfaces.py::test_default_content_surfaces` runs, **Then** `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt.

### User Story 2 - The pack extends only the core ontology (Priority: P1)

The fleet operator and the engine rely on this behaviour of ``: its pack adds terms under the core ontology and declares no second copy of a core term. It is proven independently of the other stories.

**Acceptance Scenarios**:

1. **Given** the `` connector built from the default branch, **When** `tests/test_ontology_extends_core.py::test_pack_declares_no_core_term` runs, **Then** the served Turtle declares none of the listed core terms.

### Edge Cases

- The vendor service is unreachable or rejects the credential: the connector returns the SDK typed error and never a partial result.
- An argument outside the documented inputs is refused with the SDK typed refusal and causes no effect on the vendor service.

## Requirements

- **FR-001**: Default content. Rows: `CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R001`.
- **FR-002**: The pack extends only the core ontology. Rows: `CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R002`.
- **FR-003**: Document processor agent. Rows: `CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R005`.
- **FR-004**: Stirling PDF operator agent. Rows: `CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R006`.
- **FR-005**: Platform administrator agent. Rows: `CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R007`.
- **FR-006**: Security officer agent. Rows: `CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R008`.

## Success Criteria

- **SC-001**: `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt. Rows: `CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R001`.
- **SC-002**: The served Turtle declares none of the listed core terms. Rows: `CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R002`.
- **SC-003**: The prompt `stirlingpdf-document-processor` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R005`.
- **SC-004**: The prompt `stirlingpdf-operator` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R006`.
- **SC-005**: The prompt `stirlingpdf-platform-administrator` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R007`.
- **SC-006**: The prompt `stirlingpdf-security-officer` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R008`.

## Assumptions

- The `stirlingpdf-agent` package keeps the entry point and module layout named in the rows.
- The shared SDK supplies the transport, authentication, retry and certification helpers the rows reuse.

## Traceability

| Label | Rows | Design section | Test ID | Evidence |
|---|---|---|---|---|
| FR-001 | `CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R001` | plan.md Production caller chain | T-001 | tests/test_default_content_surfaces.py::test_default_content_surfaces |
| FR-002 | `CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R002` | plan.md Production caller chain | T-002 | tests/test_ontology_extends_core.py::test_pack_declares_no_core_term |
| FR-003 | `CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R005` | [plan.md](plan.md) | T-003 | [test-spec.md](test-spec.md) |
| FR-004 | `CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R006` | [plan.md](plan.md) | T-004 | [test-spec.md](test-spec.md) |
| FR-005 | `CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R007` | [plan.md](plan.md) | T-005 | [test-spec.md](test-spec.md) |
| FR-006 | `CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R008` | [plan.md](plan.md) | T-006 | [test-spec.md](test-spec.md) |

## Cross-connector use cases

The stirlingpdf-agent connector's served record classes join with the classes other fleet connectors serve through the identities below. Each competency question joins a class this connector serves with a declared core class the fleet's queries read.

### CQ-1 Which served pdf operation records do the fleet's action queries cover?

- Join keys: the served pdf operation identity to the action catalog it rolls up onto.
- OWL: :PdfOperation rdfs:subClassOf core:Action.
- SHACL: every served pdf operation resolves to its declared core:Action parent.
- UQL: SELECT ?x WHERE { ?x a stirlingpdf:PdfOperation }.

### CQ-2 Which served pdf tool records do the fleet's tool queries cover?

- Join keys: the served pdf tool identity to the tool catalog it rolls up onto.
- OWL: :PdfTool rdfs:subClassOf core:Tool.
- SHACL: every served pdf tool resolves to its declared core:Tool parent.
- UQL: SELECT ?x WHERE { ?x a stirlingpdf:PdfTool }.

### CQ-3 Which served pdf pipeline records do the fleet's procedure queries cover?

- Join keys: the served pdf pipeline identity to the procedure catalog it rolls up onto.
- OWL: :PdfPipeline rdfs:subClassOf core:Procedure.
- SHACL: every served pdf pipeline resolves to its declared core:Procedure parent.
- UQL: SELECT ?x WHERE { ?x a stirlingpdf:PdfPipeline }.
