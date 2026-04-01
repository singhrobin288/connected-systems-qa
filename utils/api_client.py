import requests
import time
import random
import string
from utils.config import Config


class PetstoreClient:
    """API client for the Petstore Swagger API with retry logic for resilience."""

    def __init__(self, max_retries=3, backoff_factor=1):
        self.base_url = Config.PETSTORE_BASE_URL
        self.max_retries = max_retries
        self.backoff_factor = backoff_factor
        self.session = requests.Session()
        self.session.headers.update({
            "Content-Type": "application/json",
            "Accept": "application/json"
        })

    def _generate_pet_name(self):
        """Generate a unique pet name to avoid collisions on the shared sandbox."""
        suffix = ''.join(random.choices(string.ascii_lowercase, k=5))
        return f"TestPet{suffix}"

    def _request_with_retry(self, method, url, **kwargs):
        """Make an HTTP request with retry logic and exponential backoff."""
        last_exception = None

        for attempt in range(self.max_retries):
            try:
                response = method(url, timeout=10, **kwargs)

                if response.status_code in [200, 201]:
                    return response

                # Server error - retry
                if response.status_code >= 500:
                    last_exception = Exception(
                        f"Server error {response.status_code}: {response.text}"
                    )
                else:
                    # Client error - don't retry
                    response.raise_for_status()

            except requests.exceptions.RequestException as e:
                last_exception = e

            # Exponential backoff before next retry
            if attempt < self.max_retries - 1:
                wait_time = self.backoff_factor * (2 ** attempt)
                time.sleep(wait_time)

        raise last_exception

    def create_pet(self, name=None):
        """Create a new pet and return the response data."""
        pet_name = name or self._generate_pet_name()
        pet_id = random.randint(100000, 999999)

        payload = {
            "id": pet_id,
            "name": pet_name,
            "category": {"id": 1, "name": "Dogs"},
            "status": "available"
        }

        response = self._request_with_retry(
            self.session.post,
            f"{self.base_url}/pet",
            json=payload
        )

        return response.json()

    def get_pet(self, pet_id):
        """Retrieve a pet by ID to verify it was created."""
        response = self._request_with_retry(
            self.session.get,
            f"{self.base_url}/pet/{pet_id}"
        )

        return response.json()
