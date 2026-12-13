"""Bounded, GET-only content discovery for the authorized training target."""

from __future__ import annotations

import hashlib
import json
import time
from pathlib import Path
from urllib.parse import urljoin, urlparse

import httpx


BASE_URL = "https://hms-medico-77w5.vercel.app/"
ALLOWED_HOST = "hms-medico-77w5.vercel.app"
WORDLIST = Path(__file__).parents[1] / "wordlists" / "lesson_paths.txt"
NOT_FOUND_PATH = "/__codex_training_not_found_20261213__"


def response_shape(response: httpx.Response) -> dict[str, object] | None:
    """Return JSON structure metadata without retaining record values."""
    content_type = response.headers.get("content-type", "")
    if "application/json" not in content_type:
        return None

    try:
        payload = response.json()
    except ValueError:
        return {"json_parse": "failed"}

    if isinstance(payload, dict):
        shape: dict[str, object] = {"top_level_keys": sorted(payload.keys())}
        for key, value in payload.items():
            if isinstance(value, list):
                shape[f"{key}_count"] = len(value)
        return shape
    if isinstance(payload, list):
        return {"top_level_type": "list", "item_count": len(payload)}
    return {"top_level_type": type(payload).__name__}


def safe_location(response: httpx.Response) -> str | None:
    """Record redirects without exposing query data or following other hosts."""
    location = response.headers.get("location")
    if not location:
        return None

    parsed = urlparse(urljoin(BASE_URL, location))
    if parsed.hostname == ALLOWED_HOST:
        return parsed.path
    return f"external-host:{parsed.hostname or 'unknown'}"


def main() -> None:
    paths = [line.strip() for line in WORDLIST.read_text().splitlines() if line.strip()]
    observations: list[dict[str, object]] = []

    with httpx.Client(
        timeout=10,
        follow_redirects=False,
        headers={"User-Agent": "authorized-training-recon/1.0"},
    ) as client:
        for index, path in enumerate(paths):
            url = urljoin(BASE_URL, path.lstrip("/"))
            if urlparse(url).hostname != ALLOWED_HOST:
                raise RuntimeError(f"Refusing out-of-scope host for {path}")

            try:
                response = client.get(url)
                observations.append(
                    {
                        "path": path,
                        "status": response.status_code,
                        "content_type": response.headers.get("content-type", "")
                        .split(";", 1)[0],
                        "bytes": len(response.content),
                        "body_sha256": hashlib.sha256(response.content).hexdigest(),
                        "location": safe_location(response),
                        "shape": response_shape(response),
                    }
                )
            except httpx.HTTPError as exc:
                observations.append(
                    {"path": path, "error": type(exc).__name__}
                )

            if index + 1 < len(paths):
                time.sleep(0.4)

    baseline = next(
        (item for item in observations if item["path"] == NOT_FOUND_PATH),
        None,
    )
    if baseline and "body_sha256" in baseline:
        for item in observations:
            item["matches_not_found_body"] = (
                item.get("body_sha256") == baseline["body_sha256"]
            )

    print(
        json.dumps(
            {
                "target": ALLOWED_HOST,
                "method": "GET",
                "request_count": len(paths),
                "delay_seconds": 0.4,
                "observations": observations,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
