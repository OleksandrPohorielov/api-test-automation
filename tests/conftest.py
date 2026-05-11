import pytest
import requests


BASE_URL = "https://jsonplaceholder.typicode.com"
REQUEST_TIMEOUT = 10


@pytest.fixture(scope="session")
def base_url():
    return BASE_URL


@pytest.fixture(scope="session")
def api_client():
    session = requests.Session()
    session.headers.update(
        {
            "Content-Type": "application/json",
            "Accept": "application/json",
        }
    )
    return session