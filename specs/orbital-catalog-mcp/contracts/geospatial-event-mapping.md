# Seam: space object mapping

Provider: medulla MEDULLA-GEOSPATIAL-R001
Consumer: orbital-catalog-mcp CONN-ORBITAL-CATALOG-MCP-R002

## Wire shape

The declared source `orbital_celestrak_gp_catalog` sets `ontology_class` to `SpaceObject`, `records_path` to `items`, `id_field` to `OBJECT_ID` and `title_field` to `OBJECT_NAME`. The field `registeredMark` reads `OBJECT_ID` (`MEDULLA-GEOSPATIAL-R004`). The engine propagates the element sets (`MEDULLA-GEOSPATIAL-R003`) and governs the retention window (`MEDULLA-GEOSPATIAL-R005`). The connector never redeclares the class.

## Refusal codes

The connector adds no refusal code at this seam.

## Authoritative types

The geospatial-v1 `SpaceObject` class in medulla. The `source_meta` helper in `scion_sdk.ingest.live_declaration`.

## Test vectors

`tests/test_api_client.py::test_the_declared_source_maps_onto_the_space_object_class`.
