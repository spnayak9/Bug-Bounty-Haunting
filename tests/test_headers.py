import httpx
import pytest


@pytest.mark.passive
def test_homepage_responds(base_url: str, request_timeout: float) -> None:
    """Passive availability check for the challenge homepage."""
    response = httpx.get(
        base_url,
        timeout=request_timeout,
        follow_redirects=True,
        headers={"User-Agent": "authorized-bug-bounty-lab/1.0"},
    )

    assert response.status_code < 500
    assert response.url.scheme == "https"


@pytest.mark.passive
def test_security_headers_are_reportable(
    base_url: str,
    request_timeout: float,
    record_property,
) -> None:
    """Record common headers without treating every omission as a vulnerability."""
    response = httpx.get(
        base_url,
        timeout=request_timeout,
        follow_redirects=True,
        headers={"User-Agent": "authorized-bug-bounty-lab/1.0"},
    )

    for header in (
        "content-security-policy",
        "strict-transport-security",
        "x-content-type-options",
        "referrer-policy",
        "permissions-policy",
    ):
        record_property(header, response.headers.get(header, "<missing>"))

    assert response.status_code < 500

