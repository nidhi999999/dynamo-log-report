import json
from pathlib import Path

REPORT = Path("/app/report.json")
EXPECTED = {
    "total_requests": 6,
    "unique_ips": 3,
    "top_path": "/index.html",
}


def test_success_criterion_1_report_exists_and_valid_json():
    """Success criterion 1: /app/report.json exists and contains valid JSON."""
    assert REPORT.exists(), "no report.json found"
    json.loads(REPORT.read_text())


def test_success_criterion_2_total_requests():
    """Success criterion 2: total_requests equals the number of requests in the log."""
    data = json.loads(REPORT.read_text())
    assert data["total_requests"] == EXPECTED["total_requests"]


def test_success_criterion_3_unique_ips():
    """Success criterion 3: unique_ips equals the number of distinct client IPs in the log."""
    data = json.loads(REPORT.read_text())
    assert data["unique_ips"] == EXPECTED["unique_ips"]


def test_success_criterion_4_top_path():
    """Success criterion 4: top_path equals the most frequently requested path in the log."""
    data = json.loads(REPORT.read_text())
    assert data["top_path"] == EXPECTED["top_path"]
