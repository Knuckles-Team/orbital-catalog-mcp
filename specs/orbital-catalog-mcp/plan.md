# CONN-ORBITAL-CATALOG-MCP — Plan

Governing spec: [spec.md](spec.md). Rows: [requirements.md](requirements.md).
Component: Connector
Code: ../../orbital_catalog_mcp/api_client.py ../../orbital_catalog_mcp/connector_sources.py ../../tests/

## Summary

The connector serves two read tools over the public orbital catalogs and declares one ingest source that maps each object onto `SpaceObject`. A fleet agent reaches it through arbora. The runtime owner is `scion-sdk`, whose `Connector` and `client_factory` this package reuses.

## Technical Context

- **Language/Version**: Python 3.12–3.14
- **Primary Dependencies**: `scion-sdk`
- **Storage**: N/A; the connector stores nothing
- **Testing**: pytest over a mocked client; the SDK plugin covers SDK behavior
- **Target Platform**: Linux containers built by the pipelines images
- **Project Type**: connector (MCP server)
- **Performance Goals**: one document read per call
- **Constraints**: no credential; read-only; no retention code; no orbital maths
- **Scale/Scope**: two tools, one source, one bookkeeping ontology

## Constitution Check

- One owner per concept: pass. The connector owns calls and mappings; medulla owns the vocabulary.
- Connectors depend on the SDK only: pass.
- No ratchets: pass. No row adds a suppression.

## Project Structure

```text
orbital_catalog_mcp/__init__.py            existing  Connector declaration
orbital_catalog_mcp/api_client.py          existing  catalog reads and group-name guard
orbital_catalog_mcp/auth.py                existing  client from SDK components
orbital_catalog_mcp/connector_contracts.py existing  tool use, links, locations, roles
orbital_catalog_mcp/connector_sources.py   existing  declared ingest source
orbital_catalog_mcp/ontology/              existing  bookkeeping ontology
tests/test_api_client.py                   existing  bound tests
```

## Phase 0: Research

No unknowns. [research.md](research.md) grounds each caller, contract and cross-repo row.

## Phase 1: Design

- **Owner:** orbital-catalog-mcp owns every row; `scion-sdk` owns the runtime and ingest lifecycle.
- **Cohesion:** one method per catalog operation; the source declaration is data.
- **Dependency direction:** the package depends on `scion-sdk` only.
- **Interface depth:** None. The tools reuse the SDK `Connector` registration; no extra abstraction layer exists.
- **Special cases:** a group name outside the catalog character set raises before any request.
- **State:** none.
- **Environment:** Python 3.12–3.14; the tests mock the HTTP client and open no socket.

## Phase 2: Task approach

`tasks.md` holds one task line per requirement row: the tools, the source, the ontology, then the ethics check.

## Complexity Tracking

None. No row adds a suppression, an exception or a second client.

## Build contract

The repository pre-commit hooks apply. The offline suite has no live-network dependency, and each row has a bound test that runs.

## Production caller chain

1. A fleet agent reaches the server through arbora over MCP.
2. The `Connector` in `orbital_catalog_mcp/__init__.py` serves `Api.get_gp_catalog` and `Api.get_satcat_records` as tools.
3. The SDK source lifecycle reads `SOURCES` and calls the GP tool for each sweep.

## Cross-repo seams

- `MEDULLA-GEOSPATIAL-R001`: the stream maps onto `SpaceObject` ([contract](contracts/geospatial-event-mapping.md)).
- `SCION-SOURCE-INGEST-R018`: the source follows the live-feed convention ([contract](contracts/geospatial-live-feed.md)).

## Architecture

`orbital_catalog_mcp/api_client.py` holds one method per CelesTrak catalog
operation with the group-name character-set guard. `orbital_catalog_mcp/auth.py`
builds the client from SDK components (`NoAuth` — the catalogs are public
documents). The SDK `Connector` and `run` entry serve one tool per method,
the prompts, skills, ontology resources and the source declaration.

## Interfaces

Entry point `scion_sdk.connector`: `orbital-catalog-mcp = "orbital_catalog_mcp:connector"`.
Settings: `ORBITAL_CATALOG_BASE_URL`. Tools: `orbital_catalog_get_gp_catalog`,
`orbital_catalog_get_satcat_records`. Source: `orbital_celestrak_gp_catalog`
→ `SpaceObject` (geospatial-v1).

## Reuse

Auth, TLS and delegation: `scion_sdk.auth.declare.client_factory`. Paging and
bounded extract: the SDK source lifecycle. The geospatial vocabulary and its
shapes: medulla geospatial-v1 (MEDULLA-GEOSPATIAL-R001/R002); SGP4
propagation and entity resolution: medulla (R003/R004). The adapter family
convention: scion-sdk SCION-SOURCE-INGEST-R018.

## Decisions

- Two read tools, not one: the GP catalog and the SATCAT records are two
  distinct public document operations with distinct shapes (OMM JSON vs CSV).
- OMM JSON, not TLE: the GP JSON format is the only one that carries
  six-digit catalog numbers (CelesTrak's own constraint).
- Bookkeeping-only ontology: the connector declares `OrbitalCatalogSyncRun`,
  never a second copy of `SpaceObject` (the medulla mapping contract).
- Element sets are engine facts: the connector declares the catalog mark and
  lets the engine propagate natively at certification time — no orbital maths
  and no element properties in the connector.
- No retention code: the window fact is governed engine-side (R005).
- Public documents need no token: `NoAuth`, no secret in source or config.
