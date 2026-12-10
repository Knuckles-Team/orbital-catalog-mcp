# Seam: geospatial live-feed convention

Provider: scion-sdk SCION-SOURCE-INGEST-R018
Consumer: orbital-catalog-mcp CONN-ORBITAL-CATALOG-MCP-R002

## Wire shape

The source declaration follows the geospatial live-feed family convention. The SDK source lifecycle owns bounded sweeps, durable receipts and checkpoint advance (`SCION-SOURCE-INGEST-R001`). The connector holds no retention code.

## Refusal codes

The connector adds no refusal code to the sweep. The tool contracts declare `UNKNOWN_GROUP`, and the code raises a plain ValueError for a name outside the character set.

## Authoritative types

The `source_meta` helper in `scion_sdk.ingest.live_declaration`.

## Test vectors

`tests/test_api_client.py::test_the_declared_source_maps_onto_the_space_object_class`.
