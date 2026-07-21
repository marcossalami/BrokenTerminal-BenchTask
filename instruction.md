Analyze the Apache-style access log at `/app/access.log` and write a JSON report to `/app/report.json`.

The report must be valid JSON and contain exactly these fields:

1. `total_requests`: an integer equal to the number of non-empty log entries in `/app/access.log`.
2. `unique_ips`: an integer equal to the number of distinct client IP addresses in those entries.
3. `top_path`: a string containing the request path that occurs most often in valid HTTP request lines. If multiple paths are tied, return the path that appears first in the log.

Write the result exactly to `/app/report.json`. Do not modify `/app/access.log`.