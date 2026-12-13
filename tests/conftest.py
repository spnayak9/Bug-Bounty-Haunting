import os

import pytest
from dotenv import load_dotenv


load_dotenv()


@pytest.fixture(scope="session")
def base_url() -> str:
    """Return the authorized target URL without a trailing slash."""
    return os.getenv(
        "TARGET_BASE_URL",
        "https://hms-medico-77w5.vercel.app",
    ).rstrip("/")


@pytest.fixture(scope="session")
def request_timeout() -> float:
    return float(os.getenv("REQUEST_TIMEOUT", "10"))

