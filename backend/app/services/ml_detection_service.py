
import os

import requests
from dotenv import load_dotenv


load_dotenv()

ML_API_URL = os.getenv(
    "ML_API_URL",
    "http://localhost:8001"
)


def predict_security_event(event_features):

    endpoint = f"{ML_API_URL}/predict"

    try:
        response = requests.post(
            endpoint,
            json=event_features,
            timeout=10
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.Timeout:
        raise RuntimeError(
            "ML prediction service timed out."
        )

    except requests.exceptions.ConnectionError:
        raise RuntimeError(
            "Unable to connect to the ML prediction service."
        )

    except requests.exceptions.HTTPError as error:
        raise RuntimeError(
            f"ML API returned an HTTP error: {error}"
        )


def check_ml_service_health():

    try:
        response = requests.get(
            f"{ML_API_URL}/health",
            timeout=5
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException:
        return {
            "status": "unavailable",
            "model_loaded": False
        }
