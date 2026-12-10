# CONN-ORBITAL-CATALOG-MCP quickstart

Run the served proof from a fresh checkout after `uv sync --locked --extra test`:

- `uv run pytest tests/test_api_client.py::test_gp_catalog_reads_its_document -q`
- `uv run pytest tests/test_api_client.py::test_a_group_name_outside_the_celestrak_character_set_refuses -q`
- `uv run pytest tests/test_api_client.py -q`

The served scenario reads one group through `Api.get_gp_catalog`. The ingest scenario loads the declared source and checks its mapping onto `SpaceObject`.
