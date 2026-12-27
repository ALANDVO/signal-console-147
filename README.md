# signal-console-147 — Alan Vo

Current version: `1.2.0`.

> Work in progress. This checkpoint may be incomplete or fail tests. See PLAN.md and STATUS.md before use.


Truly independent web browser for AI/ML developer tools.

## About

signal-console-147 is an independent web browser focused on AI/ML developer workflows. 
It provides fundamental browsing capabilities including page fetching, status inspection,
and content rendering.

## Features (completed)

- [x] **Fetch and display web pages** - HTTP GET fetching with status, headers, and body preview
- [x] **HEAD request support** - `--head` / `-h` flag for status + headers only, no body download
- Clear error messages for unreachable hosts and invalid URLs
- Unit tested with 4 passing tests

## Quick Start

```bash
# Fetch and display a web page
python3 main.py https://example.com

# Error case: unreachable host
python3 main.py http://invalid.host.that.does.not.exist:80/
  → Error: Failed to fetch http://invalid.host.that.does.not.exist:80/: <urlopen error [Errno -2] Name or service not known>

# Error case: invalid URL scheme
python3 main.py ftp://example.com
  → Error: Unsupported URL scheme: ftp://example.com

# Use --head flag to fetch headers only (no body)
python3 main.py --head https://example.com
  → HTTP 200
     Date: Sun, 27 Dec 2026 18:25:47 GMT
     Content-Type: text/html; charset=utf-8
     ... (headers only, no body)

# Use -h short flag
python3 main.py -h https://example.com
```

## Contact

- **Website**: https://alanvo.net
- **X (Twitter)**: https://x.com/alanvoasi

## License

BSD-2-Clause

Maintainer: Alan Vo <alanvo@gmail.com>
