import random
import string
from urllib.parse import urlparse


def generate_short_code(length=6):
    """
    Generates a random short code.

    Example:
        aB3xP9
        Xy72Ab
    """

    characters = string.ascii_letters + string.digits

    short_code = "".join(
        random.choice(characters)
        for _ in range(length)
    )

    return short_code


def is_valid_url(url):
    """
    Basic URL validation.

    A valid URL should contain:
    - http:// or https://
    - Domain name
    """

    try:
        result = urlparse(url)

        return all([
            result.scheme in ("http", "https"),
            result.netloc
        ])

    except Exception:
        return False