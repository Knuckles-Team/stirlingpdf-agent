# CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT — Test specification

Governing spec: [spec.md](spec.md).

| Test ID | Requirement | Proving test | Expected observation |
|---|---|---|---|
| T-001 | `CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R001` | `tests/test_default_content_surfaces.py::test_default_content_surfaces` (planned) | `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt. |
| T-002 | `CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R002` | `tests/test_ontology_extends_core.py::test_pack_declares_no_core_term` | The served Turtle declares none of the listed core terms. |
| T-003 | `CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R005` | `tests/test_agent_rows.py` | The prompt `stirlingpdf-document-processor` has exactly one row and the row names only tools the prompt holds. |
| T-004 | `CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R006` | `tests/test_agent_rows.py` | The prompt `stirlingpdf-operator` has exactly one row and the row names only tools the prompt holds. |
| T-005 | `CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R007` | `tests/test_agent_rows.py` | The prompt `stirlingpdf-platform-administrator` has exactly one row and the row names only tools the prompt holds. |
| T-006 | `CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R008` | `tests/test_agent_rows.py` | The prompt `stirlingpdf-security-officer` has exactly one row and the row names only tools the prompt holds. |
| T-007 | `CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R009` | `tests/test_connector_declaration.py::test_the_declaration_names_only_what_the_connector_serves` | Test: every named tool and parameter is served. |

## Negative and boundary cases

Each proving test above includes the refusal or error case that its row names. A vendor outage or an unauthorised call must return the SDK typed error.

## Quality and release proof

Run `uv run pytest tests` and `pre-commit run --all-files` from the repository root. A planned test is added by the code change that lands the row.

## Row test entries

- `CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R003.1`: `tests/test_runtime_coverage.py::test_stirlingpdf_universe_is_covered` (planned; the verification change adds the test): every operation of the pinned universe fixture maps to exactly one served tool, and the test fails while listing any uncovered operation.
- `CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R004`: `tests/test_surface_aggregator.py::test_the_served_surface_is_byte_identical` (planned): the served surface reads byte-identical through the declaration module alone and through the aggregator's reachable modules.
- `CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R009`: `tests/test_tool_effects.py::test_every_served_tool_states_read_only_destructive_or_an_effect` — builds the real server and asserts every tool states its effect.



## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R003.1` | n/a: the test validates the pinned universe fixture before it maps anything | n/a: the test input is the pinned universe fixture; a missing fixture refuses the verification before any claim is made | n/a: the verification is a single test pass over a static registry; no runtime state | `CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R003.1` (a partially mapped surface fails the test; coverage is all-or-nothing) | `CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R003.1` (the mapping is deterministic: same fixture and registry, same result) | n/a: no runtime limit; the fixture is bounded by the pinned universe | n/a: the tool surface is the boundary; the verification reads the registry, not the server | `CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R003.1` (a new upstream version re-extracts the fixture and re-proves the row) |
| `CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R004` | `CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R004` (a malformed aggregator re-export refuses at the reader, naming the module and the line). | `CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R004` (the reader follows the aggregator's in-package imports; without the reachable modules it reads nothing rather than a partial surface). | n/a: the audit reads the package offline and holds no shared state. | n/a: the audit reads every reachable module in one run and reports all gaps at once. | n/a: the read is deterministic over the package content. | n/a: the read sets no limit and walks the package only. | n/a: the audit reads the package and holds no credentials. | n/a: the re-export is a module shape inside the package; a rollback restores the single-module declaration file. |
| `CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R005` | n/a: the declaration is authored code | n/a: it needs only the SDK | n/a: read once at start | n/a: built whole | n/a: deterministic | n/a: bounded | n/a: it gates certification only | n/a: older SDKs never import the module |
| `CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R010` | `CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R010` (a served tool that states no effect fails the proving test) | n/a: the row declares a static table; it holds no runtime state | n/a: the row declares a static table; it holds no runtime state | n/a: the declaration and the served tools are read together by the proving test | n/a: reading a declaration is repeatable | n/a: the row sets no limit | `CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R010` (the effect declaration is what the caller's approval rules read) | n/a: removing the row restores the prior declaration |
