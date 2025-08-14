import pytest
import json
import sys
from datetime import datetime
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from main import filter_by_date, read_logs


def filter_by_date(logs, date):
    if not date:
        return logs
    filtered = []
    for log in logs:
        if "date" in log:  # старый формат
            if log["date"] == date:
                filtered.append(log)
        elif "@timestamp" in log:  # новый формат
            try:
                log_date = datetime.fromisoformat(log["@timestamp"].replace("Z", "+00:00")).date()
                if str(log_date) == date:
                    filtered.append(log)
            except ValueError:
                continue
    return filtered


def test_read_logs(tmp_path):
    file_path = tmp_path / "test.log"
    logs = [
        {"endpoint": "/a", "response_time": 100, "date": "2025-08-14"},
        {"endpoint": "/b", "response_time": 200, "date": "2025-08-14"},
    ]
    with open(file_path, "w") as f:
        for log in logs:
            f.write(json.dumps(log) + "\n")

    result = read_logs([str(file_path)])
    assert len(result) == 2
    assert result[0]["endpoint"] == "/a"
