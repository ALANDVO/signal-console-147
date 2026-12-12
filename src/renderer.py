"""Simple text renderer for fetched web page content.

Displays the HTTP status, headers, and a truncated view of the page body.
Designed for CLI consumption.
"""

MAX_BODY_PREVIEW = 500


def render(status: int, headers: dict, body: str) -> str:
    """Render a fetched page as a string suitable for CLI output.

    Args:
        status: HTTP status code.
        headers: Response headers dict.
        body: Page body text (truncated if longer than MAX_BODY_PREVIEW).

    Returns:
        Formatted string ready for printing.
    """
    lines = []
    lines.append(f"HTTP {status}")
    for key, value in headers.items():
        lines.append(f"{key}: {value}")
    lines.append("-" * 40)
    # Truncate body preview
    preview = body[:MAX_BODY_PREVIEW]
    if len(body) > MAX_BODY_PREVIEW:
        preview += "... [truncated]"
    lines.append(preview)
    lines.append("-" * 40)
    return "\n".join(lines)


def render_status_only(status: int, headers: dict) -> str:
    """Render a minimal status-only view."""
    lines = [f"HTTP {status}"]
    for key, value in headers.items():
        lines.append(f"{key}: {value}")
    return "\n".join(lines)
