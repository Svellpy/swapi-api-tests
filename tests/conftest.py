import pytest

from utils.api_client import SWAPIClient


@pytest.fixture
def api_client():
    client = SWAPIClient()
    yield client
    client.close()
