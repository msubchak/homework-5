import json
import urllib.request
from app.logger import setup_logging
from app.config import BASE_URL, API_KEY
from app.db import db
from app.exception import (
    APIRequestError,
    JSONError,
    APIKeyError,
)


logger = setup_logging()


def get_exchange_rate_by_urllib():
    logger.info("Start func name: get_exchange_rate_by_urllib")
    logger.info(f"Start getting exchange rate | URL: {BASE_URL}")
    params = f"?app_id={API_KEY}"
    url = BASE_URL + params

    response = urllib.request.urlopen(url)
    status_code = response.getcode()

    if status_code == 404:
        logger.error("URL not found")
        raise APIRequestError("URL not found")

    if status_code == 401:
        logger.error("Invalid API key")
        raise APIKeyError("Invalid API key")

    if status_code != 200:
        logger.error(f"Request failed with status code {status_code}")
        raise APIRequestError(f"Request failed with status code {status_code}")

    try:
        data = json.loads(response.read())
    except Exception:
        logger.error("Error parsing JSON response")
        raise JSONError("Invalid JSON response")
    finally:
        logger.info("Connection closed")
        response.close()

    if "error" in data:
        logger.error(data.get("description", "API error"))
        raise JSONError(data.get("description", "API error"))

    logger.info("Request successful")
    data = data.get("rates", {})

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
    get_exchange_rate_by_urllib()
