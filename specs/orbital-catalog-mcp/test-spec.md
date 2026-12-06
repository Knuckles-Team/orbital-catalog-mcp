# CONN-ORBITAL-CATALOG-MCP — Test specification

| Test ID | Requirement | Proving test |
|---|---|---|
| T-001 | `CONN-ORBITAL-CATALOG-MCP-R001` | `tests/test_api_client.py::test_gp_catalog_reads_its_document` |
| T-002 | `CONN-ORBITAL-CATALOG-MCP-R001` | `tests/test_api_client.py::test_satcat_records_read_their_document` |
| T-003 | `CONN-ORBITAL-CATALOG-MCP-R001` | `tests/test_api_client.py::test_a_group_name_outside_the_celestrak_character_set_refuses` |
| T-004 | `CONN-ORBITAL-CATALOG-MCP-R002` | `tests/test_api_client.py::test_the_declared_source_maps_onto_the_space_object_class` |
| T-005 | `CONN-ORBITAL-CATALOG-MCP-R003` | `tests/test_api_client.py::test_the_ontology_declares_only_sync_bookkeeping` |
| T-006 | `CONN-ORBITAL-CATALOG-MCP-R004` | `tests/test_api_client.py::test_the_connector_never_tracks_a_person` |

SDK-generated behavior tests (fleet name, content, ontology, source, startup,
version) run from the SDK pytest plugin in any environment that installs it;
this repository copies none of them.
