#!/usr/bin/env python3
"""Query Prometheus for daily and 7-day baseline Availability & Latency SLI summary."""

import argparse
import datetime
import json
import statistics
import urllib.parse
import urllib.request


def prom_query_range(prom_url: str, expr: str, start_ts: float, end_ts: float, step: str = "300s") -> list[tuple[float, float]]:
    params = urllib.parse.urlencode({
        "query": expr,
        "start": f"{start_ts:.0f}",
        "end": f"{end_ts:.0f}",
        "step": step,
    })
    url = f"{prom_url.rstrip('/')}/api/v1/query_range?{params}"
    with urllib.request.urlopen(url, timeout=15) as resp:
        payload = json.loads(resp.read().decode("utf-8"))
    if payload.get("status") != "success" or not payload["data"]["result"]:
        return []
    return [(float(ts), float(val)) for ts, val in payload["data"]["result"][0]["values"] if val not in ("NaN", "+Inf", "-Inf")]


def summarize(samples: list[tuple[float, float]], tz_offset_hours: int = 7) -> dict:
    tz = datetime.timezone(datetime.timedelta(hours=tz_offset_hours))
    by_day: dict[str, list[float]] = {}
    all_vals: list[float] = []
    for ts, val in samples:
        day_key = datetime.datetime.fromtimestamp(ts, tz=tz).strftime("%Y-%m-%d")
        by_day.setdefault(day_key, []).append(val)
        all_vals.append(val)
    daily = {}
    for day, vals in sorted(by_day.items()):
        daily[day] = {
            "count": len(vals),
            "min_pct": round(min(vals) * 100.0, 4),
            "median_pct": round(statistics.median(vals) * 100.0, 4),
        }
    overall = {}
    if all_vals:
        overall = {
            "total_samples": len(all_vals),
            "min_pct": round(min(all_vals) * 100.0, 4),
            "median_pct": round(statistics.median(all_vals) * 100.0, 4),
        }
    return {"daily": daily, "overall": overall}


def main() -> None:
    ap = argparse.ArgumentParser(description="Summarize 7-day SLI baseline from Prometheus")
    ap.add_argument("--prom", default="http://localhost:9090", help="Prometheus base URL")
    ap.add_argument("--service", default="plane", help="Target service label")
    ap.add_argument("--days", type=int, default=7, help="Lookback window in days")
    args = ap.parse_args()

    now = datetime.datetime.now(datetime.timezone.utc).timestamp()
    start = now - args.days * 86400

    avail_expr = f'sli:availability:ratio_rate5m{{service="{args.service}"}}'
    lat_expr = f'sli:latency:ratio_rate5m{{service="{args.service}"}}'

    avail = summarize(prom_query_range(args.prom, avail_expr, start, now))
    lat = summarize(prom_query_range(args.prom, lat_expr, start, now))
    print(json.dumps({"service": args.service, "days": args.days, "availability": avail, "latency": lat}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
