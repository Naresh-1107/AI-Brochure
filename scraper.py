import ipaddress
import socket
from urllib.parse import urlparse
import requests
from bs4 import BeautifulSoup


def validate_public_url(raw_url: str) -> str:
    """Validates URL syntax and blocks localhost or private/internal IP ranges."""
    url = raw_url.strip()
    if not url:
        raise ValueError("Website URL cannot be empty.")

    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    parsed = urlparse(url)
    hostname = parsed.hostname

    if parsed.scheme not in ("http", "https") or not hostname or "." not in hostname:
        raise ValueError(f"Invalid URL format: '{raw_url}'")

    if hostname.lower() in ("localhost", "127.0.0.1", "0.0.0.0", "::1"):
        raise ValueError("Access to local addresses is restricted.")

    try:
        resolved_ip = socket.gethostbyname(hostname)
        ip_obj = ipaddress.ip_address(resolved_ip)
        if (
            ip_obj.is_private
            or ip_obj.is_loopback
            or ip_obj.is_link_local
            or ip_obj.is_reserved
            or ip_obj.is_multicast
        ):
            raise ValueError("Access to private or internal network resources is restricted.")
    except socket.gaierror as err:
        raise ValueError(f"Could not resolve domain '{hostname}'. Check the URL.") from err

    return url


def scrape_website(raw_url: str) -> tuple[str, str]:
    """Fetches a public webpage, removes clutter tags, and returns (title, cleaned_text)."""
    url = validate_public_url(raw_url)

    response = requests.get(
        url,
        timeout=15,
        headers={"User-Agent": "LearningBot/1.0"}
    )
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    title = soup.title.get_text(strip=True) if soup.title else "Unknown Company"

    # Remove non-content HTML elements
    for element in soup(["script", "style", "nav", "footer", "noscript", "header"]):
        element.decompose()

    content = soup.get_text(separator=" ", strip=True)
    if not content:
        raise ValueError("No readable text found on this webpage.")

    return title, content[:12000]