import pytest
from app.exception import APIRequestError, APIKeyError, JSONError
from exchange.requests_exchange import get_exchange_rate_by_request


def test_exchange_requests_successfully(mock_requests_and_db):
    mock_get, mock_db = mock_requests_and_db

    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = {
        "rates": {"USD": 1}
    }

    get_exchange_rate_by_request()

    assert mock_get.called
    assert mock_db.called


def test_exchange_requests_url_not_found(mock_requests_and_db):
    mock_get, _ = mock_requests_and_db

    mock_get.return_value.status_code = 404

    with pytest.raises(APIRequestError):
        get_exchange_rate_by_request()


def test_exchange_requests_invalid_api(mock_requests_and_db):
    mock_get, _ = mock_requests_and_db

    mock_get.return_value.status_code = 401

    with pytest.raises(APIKeyError):
        get_exchange_rate_by_request()


def test_exchange_requests_non_200_response(mock_requests_and_db):
    mock_get, _ = mock_requests_and_db

    mock_get.return_value.status_code = 500

    with pytest.raises(APIRequestError):
        get_exchange_rate_by_request()


def test_exchange_requests_json_error(mock_requests_and_db):
    mock_get, _ = mock_requests_and_db

    mock_get.return_value.status_code = 200
    mock_get.return_value.json.side_effect = Exception("JSON error")

    with pytest.raises(JSONError):
        get_exchange_rate_by_request()
