"""HTTP GET fetcher for signal-console-147.

Fetches a web page via HTTP GET and returns the response status, headers,
and body content. Designed as the first checkpoint for the browser's
network layer.
"""

import urllib.request
import urllib.error
from typing import Tuple, Optional


def fetch(url: str, timeout: float = 10.0) -> Tuple[int, dict, Optional[str]]:
    """Perform an HTTP GET and return (status, headers, body).

    Args:
        url: The URL to fetch (scheme http:// or https://).
        timeout: Request timeout in seconds.

    Returns:
        Tuple of (status_code, headers_dict, body_text_or_None).

    Raises:
        ValueError: If the URL scheme is not supported or the host is
            unreachable.
    """
    if not (url.startswith("http://") or url.startswith("https://")):
        raise ValueError(f"Unsupported URL scheme: {url}")

    try:
        req = urllib.request.Request(url, method="GET")
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            status = resp.getcode()
            headers = dict(resp.headers)
            # Read body; decode as UTF-8 fallback to latin-1
            raw = resp.read()
            try:
                body = raw.decode("utf-8")
            except UnicodeDecodeError:
                body = raw.decode("latin-1", errors="replace")
            return status, headers, body
    except urllib.error.URLError as e:
        raise ValueError(f"Failed to fetch {url}: {e}") from e


def fetch_head(url: str, timeout: float = 10.0) -> Tuple[int, dict]:
    """Perform an HTTP HEAD and return (status, headers).

    Useful for probing a resource without downloading the body.
    """
    try:
        req = urllib.request.Request(url, method="HEAD")
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.getcode(), dict(resp.headers)
    except urllib.error.URLError as e:
        raise ValueError(f"Failed HEAD fetch {url}: {e}") from e
