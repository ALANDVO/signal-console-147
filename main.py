#!/usr/bin/env python3
"""CLI entry point for signal-console-147 web browser.

Usage: python main.py <URL>

Fetches the given URL and prints a formatted view of the response.
"""

import sys
from src.fetcher import fetch
from src.renderer import render


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python main.py <URL>", file=sys.stderr)
        sys.exit(1)

    url = sys.argv[1]
    try:
        status, headers, body = fetch(url)
        print(render(status, headers, body))
    except ValueError as ve:
        print(f"Error: {ve}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Failed to fetch {url}: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
