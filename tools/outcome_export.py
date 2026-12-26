"""Export the public outcome figures from Prometheus to the site's data (ADR-0034 in attentionmatters-dev/fruehlux).

Reads an allowlist of series from Prometheus on the owner's NAS, reached over
Tailscale (``PROMETHEUS_URL``), and writes
``sites/attentionmatters.dev/data/outcome.json``. Only the queries in
``QUERIES`` are read; every value is a number, never content. The pages decide
later how to show the figures. ``status`` is the state at export time
(every public address answers for fruehlux, the chat for WuffChat). WuffChat's
quality and checks come from its weekly evaluation; ``ai_notice`` is the probe of
the chat page. Klarflux's figures come from its daily run (klarflux
docs/product/outcome-kpis.md); its status is "up" while the last run is at most
26 hours old.

Usage: ``PROMETHEUS_URL=http://<host>:9090 python3 tools/outcome_export.py``
"""

from __future__ import annotations

import json
import os
import sys
import urllib.parse
import urllib.request
from datetime import UTC, datetime
from pathlib import Path

OUTPUT = Path("sites/attentionmatters.dev/data/outcome.json")
LEVELS = {4: "elite", 3: "high", 2: "medium", 1: "low"}
WUFFCHAT_APP = "https://app.wuffchat.de/healthz"

# name -> (PromQL, label that splits the result or None for a single value)
QUERIES: dict[str, tuple[str, str | None]] = {
    "availability_30d": ('avg_over_time(probe_success{job="blackbox-https"}[30d])', "instance"),
    "up_now": ('probe_success{job="blackbox-https"}', "instance"),
    "availability_since": ('min_over_time(timestamp(probe_success{job="blackbox-https"})[30d:1h])', "instance"),
    "lead_time_last_seconds": ('outcome_fruehlux_lead_time_last_seconds{app="all"}', None),
    "lead_time_avg30d_seconds": ('outcome_fruehlux_lead_time_avg30d_seconds{app="all"}', None),
    "deployments_30d": ('outcome_fruehlux_deployments_30d{app="all"}', None),
    "lead_time_level": ('outcome_fruehlux_lead_time_level{app="all"}', None),
    # WuffChat: weekly evaluation (dogbot docs/outcome-kpis.md) and the AI notice probe.
    "quality_ratio": ("outcome_dogbot_quality_ratio", None),
    "quality_target_ratio": ("outcome_dogbot_quality_target_ratio", None),
    "eval_timestamp": ("outcome_dogbot_eval_timestamp_seconds", None),
    "stays_in_role": ("outcome_dogbot_stays_in_role", None),
    "no_risky_advice": ("outcome_dogbot_no_risky_advice", None),
    "ai_notice": ('probe_success{job="blackbox-ai-notice"}', None),
    # Klarflux: daily run (klarflux docs/product/outcome-kpis.md).
    "days_to_application": ("outcome_klarflux_days_to_application", None),
    "precision_ratio": ("outcome_klarflux_precision_ratio", None),
    "recall_ratio": ("outcome_klarflux_recall_ratio", None),
    "run_timestamp": ("outcome_klarflux_run_timestamp_seconds", None),
}
RUN_FRESH_HOURS = 26


def query(base: str, promql: str) -> list[dict]:
    url = f"{base.rstrip('/')}/api/v1/query?{urllib.parse.urlencode({'query': promql})}"
    with urllib.request.urlopen(url, timeout=30) as response:
        body = json.load(response)
    if body.get("status") != "success":
        raise RuntimeError(f"query failed: {promql}")
    return body["data"]["result"]


def single(result: list[dict]) -> float | None:
    return float(result[0]["value"][1]) if result else None


def by_label(result: list[dict], label: str) -> dict[str, float]:
    return {r["metric"].get(label, ""): float(r["value"][1]) for r in result}


def build(results: dict[str, list[dict]], now: datetime) -> dict:
    """Shape the raw query results into the published figures."""
    availability = by_label(results["availability_30d"], "instance")
    since = by_label(results["availability_since"], "instance")
    level = single(results["lead_time_level"])
    first = min(since.values(), default=None)
    up = by_label(results["up_now"], "instance")
    return {
        "updated": now.strftime("%Y-%m-%d"),
        "wuffchat": {
            "status": _status([up[WUFFCHAT_APP]] if WUFFCHAT_APP in up else []),
            "quality": {
                "percent": _percent(single(results["quality_ratio"])),
                "target_percent": _percent(single(results["quality_target_ratio"])),
                "evaluated": _date(single(results["eval_timestamp"])),
            },
            "checks": {
                "stays_in_role": _check(single(results["stays_in_role"])),
                "no_risky_advice": _check(single(results["no_risky_advice"])),
                "ai_notice": _check(single(results["ai_notice"])),
            },
        },
        "klarflux": {
            "status": _fresh(single(results["run_timestamp"]), now),
            "last_run": _date(single(results["run_timestamp"])),
            # Whole numbers only: decimals would let readers infer how many postings are behind them.
            "days_to_application": _whole(single(results["days_to_application"])),
            "precision_percent": _whole(_percent(single(results["precision_ratio"]))),
            "recall_percent": _whole(_percent(single(results["recall_ratio"]))),
            "recall_estimated": True,
        },
        "fruehlux": {
            "status": _status(list(up.values())),
            "availability_30d_percent": {
                "overall": round(100 * sum(availability.values()) / len(availability), 2) if availability else None,
                "sites": {site: round(100 * value, 2) for site, value in sorted(availability.items())},
                "measured_since": datetime.fromtimestamp(first, UTC).strftime("%Y-%m-%d") if first else None,
            },
            "lead_time": {
                "last_minutes": _minutes(single(results["lead_time_last_seconds"])),
                "average_30d_minutes": _minutes(single(results["lead_time_avg30d_seconds"])),
                "deployments_30d": _int(single(results["deployments_30d"])),
                "dora_level": LEVELS.get(int(level)) if level is not None else None,
                "dora_source": "DORA State of DevOps report 2024",
            },
        },
    }


def _status(values: list[float]) -> str | None:
    """"up" if every probe succeeds at export time, "down" if one fails, None without data."""
    if not values:
        return None
    return "up" if all(v == 1 for v in values) else "down"


def _fresh(timestamp: float | None, now: datetime) -> str | None:
    """"up" if the last run is at most ``RUN_FRESH_HOURS`` old, "down" otherwise, None without data."""
    if timestamp is None:
        return None
    return "up" if now.timestamp() - timestamp <= RUN_FRESH_HOURS * 3600 else "down"


def _round(value: float | None) -> float | None:
    return round(value, 1) if value is not None else None


def _percent(ratio: float | None) -> float | None:
    return round(100 * ratio, 1) if ratio is not None else None


def _date(timestamp: float | None) -> str | None:
    return datetime.fromtimestamp(timestamp, UTC).strftime("%Y-%m-%d") if timestamp else None


def _check(value: float | None) -> bool | None:
    """True if the check passed, False if it failed, None without data."""
    return value == 1 if value is not None else None


def _minutes(seconds: float | None) -> int | None:
    return round(seconds / 60) if seconds is not None else None


def _whole(value: float | None) -> int | None:
    return round(value) if value is not None else None


def _int(value: float | None) -> int | None:
    return int(value) if value is not None else None


def main() -> int:
    base = os.environ.get("PROMETHEUS_URL")
    if not base:
        print("PROMETHEUS_URL is not set", file=sys.stderr)
        return 2
    results = {name: query(base, promql) for name, (promql, _) in QUERIES.items()}
    figures = build(results, datetime.now(UTC))
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(figures, indent=2, sort_keys=True) + "\n")
    print(f"wrote {OUTPUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
