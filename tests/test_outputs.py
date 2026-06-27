import json
from pathlib import Path

REPORT = Path("/app/report.json")
EXPECTED = {
    "total_requests": 6,
    "unique_ips": 3,
    "top_path": "/index.html",
}


def test_report_exists():
    """The agent produced a report file."""
    assert REPORT.exists(), "no report.json found"


def test_report_valid_json():
    """The report file contains valid JSON with the required keys."""
    data = json.loads(REPORT.read_text())
    assert isinstance(data, dict), "report.json must be a JSON object"
    assert set(data.keys()) == set(EXPECTED.keys()), (
        f"expected keys {set(EXPECTED.keys())}, got {set(data.keys())}"
    )


def test_report_values():
    """The report contains correct summary statistics."""
    data = json.loads(REPORT.read_text())
    assert data["total_requests"] == EXPECTED["total_requests"]
    assert data["unique_ips"] == EXPECTED["unique_ips"]
    assert data["top_path"] == EXPECTED["top_path"]
