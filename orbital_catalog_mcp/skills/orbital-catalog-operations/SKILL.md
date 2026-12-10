---
name: orbital-catalog-operations
skill_type: skill
domain: connector
description: >-
  Read the CelesTrak orbital catalogs through the connector's MCP tools. Use
  when answering questions about catalogued satellites, element sets, object
  types, operational status or catalog recency.
---

# Orbital Catalog operations

1. Read the GP catalog with `orbital_catalog_get_gp_catalog`, naming the
   group (for example `stations`, `starlink`, `gps-ops`, `weather`, `active`).
2. Read the SATCAT records with `orbital_catalog_get_satcat_records` for the
   object type, operational status and owner that file each object.
3. Report objects with their ids, names, element epochs and the group name.
   Never invent an object the catalog does not list.
4. The catalogs model objects, never people: no answer names a natural person
   as a subject of the data.
