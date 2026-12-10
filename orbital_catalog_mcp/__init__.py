"""MCP connector for the CelesTrak orbital catalogs."""

from scion_sdk.connector import Connector

from .api_client import Api
from .auth import get_client

connector = Connector(
    api=Api,
    get_client=get_client,
    instructions=(
        "Operate the CelesTrak orbital catalogs. Read the GP catalog and the "
        "SATCAT records; the catalogs are public documents — never invent an "
        "object the catalog does not list."
    ),
)
