"""The CelesTrak orbital-catalog operations. The SDK serves one MCP tool per public method.

CelesTrak (celestrak.org) serves the NORAD catalog two ways, both public
documents with no outbound authentication:

- the GP general-perturbation catalog as OMM JSON
  (`/NORAD/elements/gp.php?GROUP=<group>&FORMAT=json`) — the only GP format
  that carries six-digit catalog numbers; one object per catalog group
  (stations, starlink, gps-ops, weather, ...);
- the SATCAT supplemental records for a group
  (`/satcat/records.php?GROUP=<group>&FORMAT=CSV`) — object type,
  operational status and owner, the facts that file each object under its
  class.

Both are read-only catalog documents: the surface has no write or delete
path. CelesTrak throttles clients, not endpoints, and 403s bulk groups
unless the request carries a descriptive User-Agent — the SDK-governed HTTP
client owns that header, retries and the cadence (SCION-SOURCE-INGEST
lifecycle); the connector holds no cache of its own. Each GP object becomes
one :SpaceObject fact of the medulla geospatial-v1 vocabulary through the
declared source mapping (:mod:`orbital_catalog_mcp.connector_sources`); the
connector never redeclares a domain class
(CONN-ORBITAL-CATALOG-MCP-R001/R002).
"""

from __future__ import annotations

import re
from typing import Any

from scion_sdk.exceptions import RefusalError

# A CelesTrak group name: alphanumerics with hyphens and underscores
# (stations, starlink, gps-ops, weather, noaa, active). The character set
# is the path-injection guard: nothing outside it reaches the URL.
_GROUP_NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]*")

GP_CATALOG_PATH = "/NORAD/elements/gp.php"
SATCAT_RECORDS_PATH = "/satcat/records.php"


class Api:
    """One method per CelesTrak orbital-catalog operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def get_gp_catalog(self, group: str) -> dict[str, Any]:
        """GET /NORAD/elements/gp.php?GROUP=<group>&FORMAT=json: read one CelesTrak GP catalog group.

        `group` names a CelesTrak catalog group (for example stations,
        starlink, gps-ops, weather, active). The OMM JSON document carries
        the element sets the engine propagates natively
        (MEDULLA-GEOSPATIAL-R003). Read-only: the catalog is a public
        document; a name outside the CelesTrak character set refuses.
        """
        if not _GROUP_NAME.fullmatch(group):
            raise RefusalError(
                "UNKNOWN_GROUP",
                f"group {group!r} is not a CelesTrak catalog group name",
            )
        elements = self._http.get(
            GP_CATALOG_PATH, params={"GROUP": group, "FORMAT": "json"}
        ).json()
        # The OMM document is a bare JSON array; the declared source reads its
        # records from `items`, so the array is served under that key.
        return {"items": elements}

    def get_satcat_records(self, group: str) -> str:
        """GET /satcat/records.php?GROUP=<group>&FORMAT=CSV: read one CelesTrak SATCAT group as CSV.

        The SATCAT records carry the object type, operational status and
        owner that file each catalogued object under its class. Read-only:
        a name outside the CelesTrak character set refuses.
        """
        if not _GROUP_NAME.fullmatch(group):
            raise RefusalError(
                "UNKNOWN_GROUP",
                f"group {group!r} is not a CelesTrak catalog group name",
            )
        return self._http.get(
            SATCAT_RECORDS_PATH, params={"GROUP": group, "FORMAT": "CSV"}
        ).text
