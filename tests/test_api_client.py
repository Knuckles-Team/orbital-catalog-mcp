"""Tests of the orbital-catalog client logic and its declarations. SDK behavior is tested by the SDK plugin."""

from __future__ import annotations

from pathlib import Path
from typing import Any
from unittest.mock import MagicMock

import pytest
from scion_sdk.exceptions import RefusalError

from orbital_catalog_mcp.api_client import Api
from orbital_catalog_mcp.connector_contracts import LOCATIONS
from orbital_catalog_mcp.connector_sources import SOURCES

PKG = Path(__file__).resolve().parents[1] / "orbital_catalog_mcp"


def _source_entries(sources: tuple[dict[str, Any], ...]) -> list[dict[str, Any]]:
    entries: list[dict[str, Any]] = []
    for declaration in sources:
        for value in declaration.values():
            if isinstance(value, list):
                entries.extend(entry for entry in value if isinstance(entry, dict))
    return entries


# spec: CONN-ORBITAL-CATALOG-MCP-R001
@pytest.mark.spec("CONN-ORBITAL-CATALOG-MCP-R001")
def test_gp_catalog_reads_its_document() -> None:
    http = MagicMock()
    http.get.return_value.json.return_value = [{"OBJECT_ID": "1998-067A"}]
    api = Api(http)

    document = api.get_gp_catalog("stations")

    http.get.assert_called_once_with(
        "/NORAD/elements/gp.php", params={"GROUP": "stations", "FORMAT": "json"}
    )
    assert document == {"items": [{"OBJECT_ID": "1998-067A"}]}


# spec: CONN-ORBITAL-CATALOG-MCP-R001
@pytest.mark.spec("CONN-ORBITAL-CATALOG-MCP-R001")
def test_satcat_records_read_their_document() -> None:
    http = MagicMock()
    api = Api(http)

    api.get_satcat_records("starlink")

    http.get.assert_called_once_with(
        "/satcat/records.php", params={"GROUP": "starlink", "FORMAT": "CSV"}
    )


# spec: CONN-ORBITAL-CATALOG-MCP-R001
@pytest.mark.spec("CONN-ORBITAL-CATALOG-MCP-R001")
@pytest.mark.parametrize(
    "group",
    [
        "../etc/passwd",
        "star link",
        "",
        "star/link",
        ".hidden",
        "group?x=1",
        "group#frag",
        "stations\n",
    ],
)
def test_a_group_name_outside_the_celestrak_character_set_refuses(group: str) -> None:
    api = Api(MagicMock())
    with pytest.raises(RefusalError) as caught:
        api.get_gp_catalog(group)
    assert caught.value.reason == "UNKNOWN_GROUP"
    with pytest.raises(RefusalError) as caught:
        api.get_satcat_records(group)
    assert caught.value.reason == "UNKNOWN_GROUP"


# spec: CONN-ORBITAL-CATALOG-MCP-R002
@pytest.mark.spec("CONN-ORBITAL-CATALOG-MCP-R002")
def test_the_declared_source_maps_onto_the_space_object_class() -> None:
    (entry,) = _source_entries(SOURCES)

    assert entry["record_type"] == "SpaceObject"
    assert entry["records_path"] == "items"
    assert entry["id_field"] == "OBJECT_ID"
    assert entry["title_field"] == "OBJECT_NAME"
    assert entry["tool"] == "orbital_catalog_get_gp_catalog"
    assert entry["mapping"]["ontology_class"] == "SpaceObject"
    assert entry["mapping"]["fields"] == {"registeredMark": "OBJECT_ID"}


# spec: CONN-ORBITAL-CATALOG-MCP-R003
@pytest.mark.spec("CONN-ORBITAL-CATALOG-MCP-R003")
def test_the_ontology_declares_only_sync_bookkeeping() -> None:
    body = (PKG / "ontology" / "orbital-catalog.ttl").read_text(encoding="utf-8")

    assert ":OrbitalCatalogSyncRun a owl:Class" in body
    assert "rdfs:subClassOf core:Event" in body
    for domain_class in (
        ":SpaceObject a",
        ":Aircraft a",
        ":Fix a",
        ":Track a",
        ":Person a",
    ):
        assert domain_class not in body, f"the connector redeclares {domain_class}"


# spec: CONN-ORBITAL-CATALOG-MCP-R004
@pytest.mark.spec("CONN-ORBITAL-CATALOG-MCP-R004")
def test_the_connector_never_tracks_a_person() -> None:
    for entry in _source_entries(SOURCES):
        assert "person" not in entry["record_type"].lower()
        assert "person" not in entry["mapping"]["ontology_class"].lower()
    for location in LOCATIONS:
        assert all("person" not in held.lower() for held in location.holds)
    body = (PKG / "ontology" / "orbital-catalog.ttl").read_text(encoding="utf-8")
    assert ":Person" not in body
