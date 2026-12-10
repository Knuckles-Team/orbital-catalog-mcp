"""The one place the orbital-catalog client is declared, from SDK components."""

from scion_sdk.auth.declare import NoAuth, client_factory

from .api_client import Api

# The CelesTrak catalogs are public documents: no outbound authentication.
# Auth scheme, TLS profile, delegation, retries and credential rotation are
# SDK components.
_http = client_factory(
    url_env="ORBITAL_CATALOG_BASE_URL",
    auth=NoAuth(),
    tls="orbital-catalog",
    delegation=False,
)


def get_client() -> Api:
    """Return the orbital-catalog client over the SDK-governed HTTP client."""
    return Api(_http())
