import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def read_report():
    assert REPORT_PATH.is_file(), "Expected /app/report.json to exist"

    with REPORT_PATH.open(encoding="utf-8") as report_file:
        return json.load(report_file)


def test_total_requests():
    """Verifies criterion 1: total_requests counts every non-empty log entry."""
    report = read_report()

    assert set(report) == {"total_requests", "unique_ips", "top_path"}
    assert isinstance(report["total_requests"], int)
    assert report["total_requests"] == 6


def test_unique_ips():
    """Verifies criterion 2: unique_ips counts distinct client IP addresses."""
    report = read_report()

    assert isinstance(report["unique_ips"], int)
    assert report["unique_ips"] == 3


def test_top_path():
    """Verifies criterion 3: top_path is the most frequent HTTP request path."""
    report = read_report()

    assert isinstance(report["top_path"], str)
    assert report["top_path"] == "/index.html"