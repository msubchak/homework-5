import pytest
from app.exception import APIRequestError, APIKeyError, JSONError
from exchange.urllib_exchange import get_exchange_rate_by_urllib


def test_exchange_urllib_successfully(mock_urllib_and_db):
    mock_urllib, mock_db = mock_urllib_and_db

    mock_response = mock_urllib.return_value
    mock_response.getcode.return_value = 200
    mock_response.read.return_value = b'{"rates": {"USD": 1}}'

    get_exchange_rate_by_urllib()

    assert mock_urllib.called
    assert mock_db.called


def test_exchange_urllib_url_not_found(mock_urllib_and_db):
    mock_urllib, _ = mock_urllib_and_db

    mock_response = mock_urllib.return_value
    mock_response.getcode.return_value = 404
    mock_response.read.return_value = b'{"rates": {"USD": 1}}'

    with pytest.raises(APIRequestError):
        get_exchange_rate_by_urllib()


def test_exchange_urllib_invalid_api(mock_urllib_and_db):
    mock_urllib, _ = mock_urllib_and_db

    mock_response = mock_urllib.return_value
    mock_response.getcode.return_value = 401
    mock_response.read.return_value = b'{"rates": {"USD": 1}}'

    with pytest.raises(APIKeyError):
        get_exchange_rate_by_urllib()


def test_exchange_urllib_non_200_response(mock_urllib_and_db):
    mock_urllib, _ = mock_urllib_and_db

    mock_response = mock_urllib.return_value
    mock_response.getcode.return_value = 500
    mock_response.read.return_value = b'{"rates": {"USD": 1}}'

    with pytest.raises(APIRequestError):
        get_exchange_rate_by_urllib()


def test_exchange_urllib_json_error(mock_urllib_and_db):
    mock_urllib, _ = mock_urllib_and_db

    mock_response = mock_urllib.return_value
    mock_response.getcode.return_value = 200
    mock_response.read.side_effect = Exception("JSON error")

    with pytest.raises(JSONError):
        get_exchange_rate_by_urllib()
