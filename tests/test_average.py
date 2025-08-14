import pytest
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from reports.average_report import AverageReport


def test_average_report_basic():
    logs = [
        {"url": "/api/v1/user", "response_time": 0.1},
        {"url": "/api/v1/user", "response_time": 0.2},
        {"url": "/api/v1/order", "response_time": 0.3},
    ]
    report = AverageReport()
    result = report.generate(logs)

    assert len(result) == 2
    user = next(r for r in result if r["endpoint"] == "/api/v1/user")
    assert user["count"] == 2
    assert user["avg_time_sec"] == 0.15


def test_average_report_empty():
    report = AverageReport()
    result = report.generate([])
    assert result == []


def test_average_report_invalid_logs():
    logs = [
        {"endpoint": "/api/v1/user"},  # no response_time
        {"response_time": 100},        # no endpoint
    ]
    report = AverageReport()
    result = report.generate(logs)
    assert result == []
