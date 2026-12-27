#!/usr/bin/env python3
"""CLI entry point for signal-console-147 web browser.

Usage:
  python main.py <URL>              # fetch and render full page
  python main.py --head <URL>       # fetch HEAD, show status + headers only

Fetches the given URL and prints a formatted view of the response.
"""

import sys
from src.fetcher import fetch, fetch_head
from src.renderer import render, render_status_only


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python main.py <URL>", file=sys.stderr)
        sys.exit(1)

    url = sys.argv[-1]  # last argument is always the URL
    is_head = False

    # Check if --head or -h flag is present among the preceding args
    args_excluding_url = sys.argv[1:-1] if len(sys.argv) > 2 else []
    if "--head" in args_excluding_url or "-h" in args_excluding_url:
        is_head = True

    try:
        if is_head:
            status, headers = fetch_head(url)
            print(render_status_only(status, headers))
        else:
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
