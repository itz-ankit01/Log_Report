"""Verifier for the log-report task.

Each test maps 1:1 to a numbered success criterion in instruction.md and asserts
the actual value computed from /app/access.log, not merely that a file exists.

Expected values for the shipped /app/access.log (6 request lines):
    total_requests = 6
    unique_ips     = 3   (192.168.0.1, 192.168.0.2, 10.0.0.5)
    top_path       = "/index.html"  (3 hits vs /about.html 2, /api/login 1)
"""

import json
from pathlib import Path

import pytest

REPORT_PATH = Path("/app/report.json")


@pytest.fixture(scope="module")
def report():
    """The report exists at /app/report.json and is valid JSON (output format)."""
    assert REPORT_PATH.exists(), "no /app/report.json found"
    with REPORT_PATH.open() as f:
        data = json.load(f)
    assert isinstance(data, dict), "report.json must contain a JSON object"
    return data


def test_total_requests(report):
    """Criterion 1: total_requests is the integer count of request lines (6)."""
    assert "total_requests" in report, "missing key: total_requests"
    assert report["total_requests"] == 6, (
        f"expected total_requests=6, got {report['total_requests']!r}"
    )


def test_unique_ips(report):
    """Criterion 2: unique_ips is the integer count of distinct client IPs (3)."""
    assert "unique_ips" in report, "missing key: unique_ips"
    assert report["unique_ips"] == 3, (
        f"expected unique_ips=3, got {report['unique_ips']!r}"
    )


def test_top_path(report):
    """Criterion 3: top_path is the most requested path ("/index.html")."""
    assert "top_path" in report, "missing key: top_path"
    assert report["top_path"] == "/index.html", (
        f"expected top_path='/index.html', got {report['top_path']!r}"
    )
