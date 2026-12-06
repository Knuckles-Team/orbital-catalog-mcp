# CONN-ORBITAL-CATALOG-MCP — Plan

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

Auth, TLS, delegation and retries: `scion_sdk.auth.client_factory`. Paging and
bounded extract: the SDK source lifecycle. The geospatial vocabulary and its
shapes: medulla geospatial-v1 (MEDULLA-GEOSPATIAL-R001/R002); SGP4
propagation and entity resolution: medulla (R003/R004). The adapter family
convention: scion-sdk SCION-SOURCE-INGEST-R018/R018.1.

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
