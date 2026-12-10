# orbital-catalog-mcp

![PyPI - Version](https://img.shields.io/pypi/v/orbital-catalog-mcp)
![PyPI - License](https://img.shields.io/pypi/l/orbital-catalog-mcp)
![GitHub last commit](https://img.shields.io/github/last-commit/Knuckles-Team/orbital-catalog-mcp)

> MCP connector for the CelesTrak orbital catalogs.

## Overview

The SDK serves everything over MCP: tools, prompts, skills, ontology resources and the data-source declaration (`connector://resources`).

Each GP catalog object becomes one `SpaceObject` fact of the medulla
geospatial-v1 vocabulary through the declared source mapping — the connector
never redeclares a domain class, models catalogued objects only (never
people), and leaves bounded sweeps, durable receipts, the retention window
and SGP4 propagation to the SDK, the engine and the vocabulary. See
`specs/orbital-catalog-mcp/`.

## Tools

The SDK serves one tool per `Api` method of `orbital_catalog_mcp/api_client.py`, named `<prefix>_<method>`. Every tool is read-only.

| Tool | What it does |
|---|---|
| `orbital_catalog_get_gp_catalog` | GET /NORAD/elements/gp.php?GROUP=<group>&FORMAT=json: read one CelesTrak GP catalog group. |
| `orbital_catalog_get_satcat_records` | GET /satcat/records.php?GROUP=<group>&FORMAT=CSV: read one CelesTrak SATCAT group as CSV. |

## Data sources

Declared in `orbital_catalog_mcp/connector_sources.py` and served as `connector://resources`.

| Source | Tool | Record type |
|---|---|---|
| `orbital_celestrak_gp_catalog` | `orbital_catalog_get_gp_catalog` | `SpaceObject` |

## Installation

```bash
pip install orbital-catalog-mcp
orbital-catalog-mcp --transport stdio
```

For HTTP, `orbital-catalog-mcp --transport streamable-http --host 0.0.0.0 --port 8000`. The connector is also published as a container image by the shared release pipeline.

## Configuration

| Variable | Kind |
|---|---|
| `ORBITAL_CATALOG_BASE_URL` | Endpoint |

`ORBITAL_CATALOG_BASE_URL` — the CelesTrak catalog base
(e.g. `https://celestrak.org`). The catalogs are public documents: no token
is required.

Transport, auth, TLS profile, retries and credential rotation are SDK components; see the scion-sdk documentation for the inherited `SCION_*` and `MCP_*` variables.

## Specifications

Every behavior is a row in `specs/orbital-catalog-mcp/` with a bound test (`specs/README.md` indexes the specs). Status is computed, never written.

## Development

```bash
uv sync --all-extras
uv run pytest
pre-commit run --all-files
```

`AGENTS.md` holds the contributor guidance, the spec-driven flow and the release steps (bump first, tag last).

## License

MIT. See `LICENSE`.
