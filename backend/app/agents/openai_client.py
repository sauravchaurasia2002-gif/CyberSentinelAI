
import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

# Locate the project root directory.
PROJECT_ROOT = Path(__file__).resolve().parents[3]

# Load environment variables from the project root .env file.
load_dotenv(PROJECT_ROOT / ".env")

# Read OpenAI configuration.
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")


def get_openai_client() -> OpenAI:
    """
    Create and return an OpenAI API client.
    """

    if not OPENAI_API_KEY:
        raise ValueError(
            "OPENAI_API_KEY is missing. "
            "Please configure it in the project .env file."
        )

    return OpenAI(api_key=OPENAI_API_KEY)


def get_openai_model() -> str:
    """
    Return the configured OpenAI model name.
    """

    return OPENAI_MODEL
