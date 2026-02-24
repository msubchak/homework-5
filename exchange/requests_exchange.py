import requests
from app.config import BASE_URL, API_KEY
from app.logger import setup_logging
from app.db import db
from app.exception import (
    APIRequestError,
    JSONError,
    APIKeyError,
)


logger = setup_logging()


def get_exchange_rate_by_request():
    logger.info("Start func name: get_exchange_rate_by_request")
    logger.info(f"Start getting exchange rate | URL: {BASE_URL}")
    response = requests.get(BASE_URL, params={"app_id": API_KEY})

    if response.status_code == 404:
        logger.error("URL not found")
        raise APIRequestError("URL not found")

    if response.status_code == 401:
        logger.error("Invalid API key")
        raise APIKeyError("Invalid API key")

    if response.status_code != 200:
        logger.error(f"Request failed with status code {response.status_code}")
        raise APIRequestError(
            f"Request failed with status code {response.status_code}"
        )

    try:
        data = response.json()
    except Exception:
        logger.error("Invalid JSON response")
        raise JSONError("Invalid JSON response")

    if "error" in data:
        logger.error(data.get("description", "API error"))
        raise JSONError(data.get("description", "API error"))

    logger.info("Request successful")
    data = response.json()["rates"]

    for currency, rate in data.items():
        logger.info(
            f"Add exchange rate to database | "
            f"Currency: {currency} | Rate: {rate}"
        )
        db.add_new_one({
            "currency": currency,
            "rate": rate,
        })
    logger.info("Response finished")


if __name__ == "__main__":
    get_exchange_rate_by_request()
