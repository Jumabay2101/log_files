import argparse
import json
import sys
from pathlib import Path
from tabulate import tabulate
from datetime import datetime

from reports.average_report import AverageReport


def parse_args():
    parser = argparse.ArgumentParser(description="Log file processing tool")
    parser.add_argument("--file", nargs="+", required=True, help="Path to log files (one or more)")
    parser.add_argument("--report", required=True, choices=["average"], help="Report type")
    parser.add_argument("--date", required=False, help="Filter by date (YYYY-MM-DD)")
    return parser.parse_args()


def read_logs(files):
    logs = []
    for file in files:
        path = Path(file)
        if not path.exists():
            print(f"Error: File {file} not found", file=sys.stderr)
            sys.exit(1)
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                try:
                    log = json.loads(line.strip())
                    logs.append(log)
                except json.JSONDecodeError:
                    continue
    return logs


def filter_by_date(logs, date):
    if not date:
        return logs
    filtered = []
    for log in logs:
        timestamp = log.get("@timestamp")
        if timestamp:
            try:
                log_date = datetime.fromisoformat(timestamp.replace("Z", "+00:00")).date()
                if str(log_date) == date:
                    filtered.append(log)
            except ValueError:
                continue
    return filtered


def main():
    args = parse_args()

    logs = read_logs(args.file)
    logs = filter_by_date(logs, args.date)

    if args.report == "average":
        report = AverageReport()
    else:
        print(f"Error: Report {args.report} not supported", file=sys.stderr)
        sys.exit(1)

    data = report.generate(logs)

    if not data:
        print("No data for the given filters.")
        return

    print(tabulate(data, headers="keys", tablefmt="github"))


if __name__ == "__main__":
    main()
