# CONN-ORBITAL-CATALOG-MCP — Orbital Catalog connector

Owner: orbital-catalog-mcp.

## Outcome

The orbital-catalog connector serves the CelesTrak catalog surface over MCP:
one read tool per public catalog operation, and one declared ingest source
that maps each catalogued object onto the medulla geospatial-v1
`:SpaceObject` class — so catalogued satellites enter the world model through
one vocabulary, with the element sets propagated natively in the engine, the
source's citation and provenance on the evidence spine, and with no person as
a subject anywhere in the catalog.

## Caller chain

A caller reads the catalogs through the served tools
`orbital_catalog_get_gp_catalog` and `orbital_catalog_get_satcat_records`
(`orbital_catalog_mcp/api_client.py`); the SDK serves one tool per `Api`
method and the declared source (`orbital_catalog_mcp/connector_sources.py`)
through `connector://resources`. Ingestion rides the SDK source lifecycle
(SCION-SOURCE-INGEST-R001: bounded extract, durable receipts, checkpoint
advance); the retention window for this slow-changing catalog is a governed
engine fact (MEDULLA-GEOSPATIAL-R005) — the connector holds no retention
code of its own.

## Cross-repo seams

- Binds the medulla contract `specs/geospatial-world-model/contracts/connector-geospatial-mapping.md`
  (MEDULLA-GEOSPATIAL-R001 vocabulary, MEDULLA-GEOSPATIAL-R002 shapes): the
  stream maps onto `:SpaceObject`; it never re-declares a domain class.
- Binds the scion-sdk contract `specs/scion-source-ingest/contracts/geospatial-live-feed.md`
  (SCION-SOURCE-INGEST-R018): the source declaration and the `ontology_class`
  hint follow the geospatial live-feed family convention.

## Scope

In scope: the catalog operations, the source mapping, the prompts, skills and
ontology bookkeeping of the orbital-catalog surface.
Out of scope: server start, tests of SDK behavior, version files, container
rendering and gates (the SDK and pipelines own them); the geospatial
vocabulary itself (medulla); SGP4 propagation (the engine,
MEDULLA-GEOSPATIAL-R003); retention enforcement (the engine).

## Why a new spec

No spec in this repository owns the CelesTrak catalog operations, and no
connector spec owns the orbital-catalog surface. The geospatial vocabulary
this connector maps onto is owned by medulla (MEDULLA-GEOSPATIAL); the
adapter family convention is owned by scion-sdk
(SCION-SOURCE-INGEST-R018). This spec owns this connector's behavior against
those contracts.
