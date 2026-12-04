"""Session and conversion KPIs with user-level deduplication."""
from __future__ import annotations

import math
from collections import defaultdict
from typing import Any


def validate_records(records: Any) -> list[str]:
    if not isinstance(records, list):
        return ["records must be a list"]
    errors: list[str] = []
    for index, row in enumerate(records):
        if not isinstance(row, dict):
            errors.append(f"record[{index}] must be an object")
            continue
        event_name = row.get("event_name", "unknown")
        if not isinstance(event_name, str) or not event_name.strip():
            errors.append(f"record[{index}].event_name must be non-empty text")
        if "revenue" in row:
            try:
                revenue = float(row["revenue"])
            except (TypeError, ValueError):
                errors.append(f"record[{index}].revenue must be numeric")
                continue
            if not math.isfinite(revenue) or revenue < 0:
                errors.append(f"record[{index}].revenue must be finite and non-negative")
    return errors


def analyze(records: list[dict[str, Any]]) -> dict[str, Any]:
    errors = validate_records(records)
    if errors:
        raise ValueError("; ".join(errors))

    users: set[str] = set()
    sessions: set[str] = set()
    converted_users: set[str] = set()
    events: dict[str, int] = defaultdict(int)
    revenue = 0.0
    for row in records:
        user_id = row.get("user_id")
        session_id = row.get("session_id")
        event_name = row.get("event_name", "unknown")
        if user_id:
            users.add(str(user_id))
        if session_id:
            sessions.add(str(session_id))
        events[event_name] += 1
        if event_name in {"purchase", "conversion"}:
            if user_id:
                converted_users.add(str(user_id))
            revenue += float(row.get("revenue", 0))

    return {
        "active_users": len(users),
        "sessions": len(sessions),
        "converted_users": len(converted_users),
        "conversion_rate": round(len(converted_users) / len(users), 4) if users else 0.0,
        "revenue": round(revenue, 2),
        "events_by_name": dict(sorted(events.items())),
    }
