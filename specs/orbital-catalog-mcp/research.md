# CONN-ORBITAL-CATALOG-MCP — Research

Governing spec: [spec.md](spec.md). Plan: [plan.md](plan.md).

## Grounding

- Entry point: `orbital_catalog_mcp/api_client.py:46` serves `Api.get_gp_catalog` as a tool.
- Entry point: `orbital_catalog_mcp/api_client.py:64` serves `Api.get_satcat_records` as a tool.
- Contract: the `_GROUP_NAME` pattern at `orbital_catalog_mcp/api_client.py:34` rejects names outside the catalog character set.
- Contract: `orbital_catalog_mcp/connector_contracts.py:28` and `orbital_catalog_mcp/connector_contracts.py:39` declare the typed refusal `UNKNOWN_GROUP`.
- Contract: `orbital_catalog_mcp/connector_contracts.py:56` declares the data location for the stream.
- Entry point: `orbital_catalog_mcp/auth.py:10` builds the SDK-governed client with no outbound auth, and `orbital_catalog_mcp/auth.py:18` returns it.
- Data store: none held by the connector; `orbital_catalog_mcp/connector_sources.py:46` hands records to the engine.
- Source declaration: `orbital_catalog_mcp/connector_sources.py:46` declares the one stream.
- Existing rows: `CONN-ORBITAL-CATALOG-MCP-R001` to `CONN-ORBITAL-CATALOG-MCP-R004` in [requirements.md](requirements.md).
- Tests: `tests/test_api_client.py:29` and `tests/test_api_client.py:67` bind the read and the group guard.
- Cross-repo row: `MEDULLA-GEOSPATIAL-R001` owns the `SpaceObject` vocabulary.
- Cross-repo row: `MEDULLA-GEOSPATIAL-R003` owns element-set propagation.
- Cross-repo row: `MEDULLA-GEOSPATIAL-R004` owns entity resolution by catalog mark.
- Cross-repo row: `MEDULLA-GEOSPATIAL-R005` owns the retention window.
- Cross-repo row: `SCION-SOURCE-INGEST-R001` owns bounded sweeps and durable receipts.
- Cross-repo row: `SCION-SOURCE-INGEST-R018` owns the geospatial live-feed convention.

## Assumptions

- A-1: The catalogs are public documents that need no credential. Status: resolved-by-fact `orbital_catalog_mcp/auth.py:10`. Decision: use `NoAuth`.
- A-2: The group name is the only caller input. Status: resolved-by-fact `orbital_catalog_mcp/api_client.py:46`. Decision: guard that one input.
- A-3: A bad group name raises a ValueError. Status: decided D-1. Decision: the tool contract names `UNKNOWN_GROUP`; the SDK serves the error without that code (R-1).
- A-4: The retention window is an engine fact. Status: resolved-by-fact `orbital_catalog_mcp/connector_sources.py:1`. Decision: the connector holds no retention code.
- A-5: The catalog mark is the only declared field. Status: resolved-by-fact `orbital_catalog_mcp/connector_sources.py:55`. Decision: the element sets ride the record and the engine propagates them.

## Gap sweep

- crud: CONN-ORBITAL-CATALOG-MCP-R001
- consumers: CONN-ORBITAL-CATALOG-MCP-R002
- config: n/a: the one setting, the base URL, is read by the SDK client factory and adds no behavior
- docs: CONN-ORBITAL-CATALOG-MCP-R004
- observability: n/a: the SDK serve path owns trace events and metrics for every tool
- security-privacy: CONN-ORBITAL-CATALOG-MCP-R004
- performance: n/a: one document read per call, bounded by the SDK client
- deploy: n/a: the SDK and pipelines own images and rendering
- non-goals: CONN-ORBITAL-CATALOG-MCP-R003

## Contradictions

- same-repo: none found against the four rows of this repository
- cross-repo-index: none found; the index is absent locally, so the cited rows are checked by name only
- constitution: none found
- ecosystem-boundaries: none found; the connector owns calls and mappings only, medulla owns the vocabulary and the propagation
- C-1: The contract names `UNKNOWN_GROUP` but the client raises `ValueError`. Resolution: decided D-1.
- C-2: The contract result fields name `OBJECT_NAME`, `OBJECT_ID` and `EPOCH`, while the GP tool returns the array under `items` (`orbital_catalog_mcp/api_client.py:62`). Resolution: decided D-2.

## Alternatives

- One tool for both catalogs. Rejected: the GP document and the SATCAT records have distinct shapes (JSON and CSV).
- TLE format for the GP read. Rejected: the JSON format alone carries six-digit catalog numbers.
- Redeclare `SpaceObject` in the connector ontology. Rejected: medulla owns the class and the mapping contract forbids copies.
- Propagate orbits in the connector. Rejected: the engine owns the domain maths.

## Decisions

- D-1: The contract names the typed code, and the code raises a plain ValueError. (Superseded by CONN-ORBITAL-CATALOG-MCP-R005: SDK 0.16 ships `RefusalError`, so the declared refusal now rides the typed-refusal exception and carries its code.)
- D-2: The contract result fields describe the objects inside `items`, and the declaration reads that path.
- D-3: The connector keeps the contract code as a declared name and raises plain exceptions, because the SDK offers no code mapping. (Superseded by CONN-ORBITAL-CATALOG-MCP-R005: SDK 0.16 ships `RefusalError`, so the declared refusal now rides the typed-refusal exception and carries its code.)
- D-4: The index note says the rows are checked by name only, and the plan cites no unverified sub-row.

## SDK refusal mapping

Fact: the SDK invokes an `Api` method with no exception handler (`scion_sdk/mcp/_method_invoke.py:98-137`). The served middleware stack puts `TypedRefusalErrorHandlingMiddleware` first (`scion_sdk/mcp/middleware.py:125-128`). That class passes through only an exception with an integer `code` and a string `reason`, or a `PermissionError` (`scion_sdk/mcp/middleware.py:59-78`). A plain ValueError or TypeError falls to the stock handler, which returns the MCP error `-32602 Invalid params: <message>` (`fastmcp/server/middleware/error_handling.py:105-106`). The SDK reads `Refusal(code=...)` entries only to render the contract graph and to count declared refusals (`scion_sdk/surface_contracts/__init__.py:335-341`, `:565-570`). It maps no code onto a raised exception. The caller sees the message text and the invalid-params code, and never the contract code.

## Review

- Author: connector author agent
- Reviewer: independent reviewer agent
- R-1: The contract declares UNKNOWN_GROUP, yet the code raises a plain ValueError and the SDK never maps the code. Closed by: decided D-3.
- R-2: C-2 said the GP tool returns the document unchanged, and the code and its test show the array served under `items`. Closed by: decided D-2.
- R-3: Four citations of the source declaration and the SATCAT method pointed at the wrong lines. Closed by: CONN-ORBITAL-CATALOG-MCP-R002.
- R-4: A seam file said the engine refuses an unknown class, and no code or test shows it. Closed by: CONN-ORBITAL-CATALOG-MCP-R002.
- R-5: The index note named a gate run that the review could not reproduce, and the plan cited an unverified R018.1 row. Closed by: decided D-4.
