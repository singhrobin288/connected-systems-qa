import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Config:
    """Centralised configuration loaded from environment variables."""

    # Petstore API
    PETSTORE_BASE_URL = os.getenv("PETSTORE_BASE_URL", "https://petstore.swagger.io/v2")

    # SauceDemo UI
    SAUCEDEMO_BASE_URL = os.getenv("SAUCEDEMO_BASE_URL", "https://www.saucedemo.com")
    SAUCEDEMO_USERNAME = os.getenv("SAUCEDEMO_USERNAME", "standard_user")
    SAUCEDEMO_PASSWORD = os.getenv("SAUCEDEMO_PASSWORD", "secret_sauce")

    # Browser settings
    HEADLESS = os.getenv("HEADLESS", "true").lower() == "true"
