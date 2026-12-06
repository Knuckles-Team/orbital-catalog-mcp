# orbital-catalog-mcp

MCP connector for the CelesTrak orbital catalogs. The SDK serves everything over MCP:
tools, prompts, skills, ontology resources and the data-source declaration
(`connector://resources`).

    pip install orbital-catalog-mcp
    orbital-catalog-mcp --transport stdio

Settings: `ORBITAL_CATALOG_BASE_URL` — the CelesTrak catalog base
(e.g. `https://celestrak.org`). The catalogs are public documents: no token
is required.

Each GP catalog object becomes one `SpaceObject` fact of the medulla
geospatial-v1 vocabulary through the declared source mapping — the connector
never re-declares a domain class, models catalogued objects only (never
people), and leaves bounded sweeps, durable receipts, the retention window
and SGP4 propagation to the SDK, the engine and the vocabulary. See
`specs/orbital-catalog-mcp/`.
