"""Declared data sources: typed data the SDK reads with `load_declaration`.

The CelesTrak GP stream maps onto the medulla geospatial-v1 vocabulary: one
catalogued object becomes one :SpaceObject (MEDULLA-GEOSPATIAL-R001) through
the `ontology_class` hint, never by re-declaring the class here. The declared
field carries the catalog mark (:registeredMark from the record's OBJECT_ID —
the entity-resolution key, MEDULLA-GEOSPATIAL-R004); the element sets
propagate natively in the engine at certification time from the record's
element fields (MEDULLA-GEOSPATIAL-R003 domain maths stay in the engine),
and the SATCAT companion read (object type, operational status, owner) rides
the evidence spine the same way. The US-government-origin data carries no
licence; citation is requested and rides the evidence spine per the mapping
contract's rule 5. Bounded sweeps and durable receipts are the SDK source
lifecycle (SCION-SOURCE-INGEST-R001); the retention window for this
slow-changing catalog is a governed engine fact (MEDULLA-GEOSPATIAL-R005) —
the connector holds no retention code of its own.
See CONN-ORBITAL-CATALOG-MCP-R002 and the binding contracts: medulla
specs/geospatial-world-model/contracts/connector-geospatial-mapping.md and
scion-sdk specs/scion-source-ingest/contracts/geospatial-live-feed.md.
"""

from scion_sdk.ingest.live_declaration import source_meta

SCHEMA_VERSION = 1

SOURCES = (
    source_meta(
        tool="orbital_catalog_get_gp_catalog",
        source_id="orbital_celestrak_gp_catalog",
        record_type="SpaceObject",
        records_path="items",
        id_field="OBJECT_ID",
        title_field="OBJECT_NAME",
        ontology_class="SpaceObject",
        fields={"registeredMark": "OBJECT_ID"},
    ),
)
