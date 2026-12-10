"""What the orbital-catalog surface declares: tool use, links, data locations and roles.

The SDK serves these as the `ontology://` contracts resource and answers "how
do I do task X" from them. Every tool is called by a step and named by a link.
The location holds the medulla geospatial-v1 class the stream maps onto
(:SpaceObject, MEDULLA-GEOSPATIAL-R001); the connector's own ontology
declares only its sync-lifecycle bookkeeping (CONN-ORBITAL-CATALOG-MCP-R003).
"""

from scion_sdk.surface_contracts import (
    BusinessRole,
    DataLocation,
    Refusal,
    SurfaceLink,
    ToolStep,
    ToolUseContract,
)

CONTRACTS = (
    ToolUseContract(
        "read-orbital-catalog",
        (
            ToolStep(
                "orbital_catalog_get_gp_catalog",
                params=("group",),
                result=("OBJECT_NAME", "OBJECT_ID", "EPOCH"),
                refusals=(
                    Refusal(
                        "UNKNOWN_GROUP",
                        "the group name is outside the CelesTrak catalog-group character set",
                    ),
                ),
            ),
            ToolStep(
                "orbital_catalog_get_satcat_records",
                params=("group",),
                result=("CSV",),
                refusals=(
                    Refusal(
                        "UNKNOWN_GROUP",
                        "the group name is outside the CelesTrak catalog-group character set",
                    ),
                ),
            ),
        ),
    ),
)
LINKS = (
    SurfaceLink(
        "read-orbital-catalog",
        tools=("orbital_catalog_get_gp_catalog", "orbital_catalog_get_satcat_records"),
        prompts=("orbital-catalog-operator", "orbital-catalog-steward"),
        skills=("orbital-catalog-operations",),
    ),
)
LOCATIONS = (
    DataLocation(
        "orbital_celestrak_gp_catalog",
        ("SpaceObject",),
        "ORBITAL_CATALOG_BASE_URL",
        "orbital_catalog_get_gp_catalog",
        federation_key="OBJECT_ID",
    ),
)
ROLES = (BusinessRole("steward", tasks=("read-orbital-catalog",)),)
