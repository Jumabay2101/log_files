from collections import defaultdict
from .base import Report


class AverageReport(Report):
    def generate(self, logs):
        if not logs:
            return []

        stats = defaultdict(lambda: {"count": 0, "total_time": 0})

        for log in logs:
            endpoint = log.get("url")
            response_time = log.get("response_time")
            if endpoint and isinstance(response_time, (int, float)):
                stats[endpoint]["count"] += 1
                stats[endpoint]["total_time"] += response_time  # already in seconds

        result = []
        for endpoint, values in stats.items():
            avg_time = values["total_time"] / values["count"]
            result.append({
                "endpoint": endpoint,
                "count": values["count"],
                "avg_time_sec": round(avg_time, 4)
            })

        result.sort(key=lambda x: x["endpoint"])
        return result
