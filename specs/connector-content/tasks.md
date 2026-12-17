# CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT — Implementation tasks

Governing spec: [spec.md](spec.md). Design: [plan.md](plan.md). Rows: [requirements.md](requirements.md).

Each task line reads `- [ ] T001 [P] [US1] <ID>-R012.4 description`. Tasks run producer first; a checked task has landed.

- [x] T001 [US1] CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R001 Default content.
- [x] T002 [US2] CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R002 The pack extends only the core ontology.
- [ ] T003 [US1] CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R003.1 Add the runtime coverage verification: `tests/test_runtime_coverage.py` loads the pinned Stirling PDF API universe fixture and the served tool registry and asserts that every universe operation maps to exactly one served tool; bound test `tests/test_runtime_coverage.py::test_stirlingpdf_universe_is_covered` (planned).
- [ ] T004 [US1] CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R004 Serve the surface through the package aggregator: keep the declaration module as the re-export, keep the served surface byte-identical and bind the differential test.
- [ ] T005 [US1] CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R005 Document processor agent.
- [ ] T006 [US1] CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R006 Stirling PDF operator agent.
- [ ] T007 [US1] CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R007 Platform administrator agent.
- [ ] T008 [US1] CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R008 Security officer agent.
- [ ] T009 [US1] CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R009 The connector declares what it provides to the core.
- [ ] T010 [US1] CONN-STIRLINGPDF-AGENT-CONNECTOR-CONTENT-R010 Every hand-written tool states its effect: read, write or destructive.
