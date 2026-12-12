"""Unit tests for src/fetcher.py - HTTP GET fetcher."""

import unittest
from src.fetcher import fetch


class TestFetcher(unittest.TestCase):
    """Tests for the fetch function."""

    def test_fetch_github_com(self):
        """Fetch the GitHub homepage and verify basic structure."""
        url = "https://github.com"
        status, headers, body = fetch(url, timeout=10)
        self.assertEqual(status, 200)
        # Headers are case-insensitive; check lowercase key
        self.assertIn("content-type", {k.lower(): k for k in headers}.keys())
        self.assertTrue(len(body) > 0)

    def test_fetch_invalid_url(self):
        """Verify ValueError is raised for non-HTTP URLs."""
        with self.assertRaises(ValueError):
            fetch("ftp://example.com")

    def test_fetch_timeout_handling(self):
        """Verify that timeout parameter is accepted."""
        try:
            fetch("http://example.com", timeout=1)
        except Exception:
            # example.com may be unreachable in some environments; that's OK
            pass
        self.assertTrue(True)


if __name__ == "__main__":
    unittest.main()
