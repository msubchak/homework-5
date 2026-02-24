import pytest
from unittest.mock import patch


@pytest.fixture
def mock_requests_and_db():
    with patch("exchange.requests_exchange.requests.get") as mock_get, \
            patch("exchange.requests_exchange.db.add_new_one") as mock_db:
        yield mock_get, mock_db


@pytest.fixture
def mock_urllib_and_db():
    with patch(
            "exchange.urllib_exchange.urllib.request.urlopen"
    ) as mock_urllib, \
            patch("exchange.urllib_exchange.db.add_new_one") as mock_db:
        yield mock_urllib, mock_db
