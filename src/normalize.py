from __future__ import annotations

from datetime import datetime
from typing import Dict, List

DATETIME_FIELDS = ["created_at", "updated_at"]
TEXT_FIELDS = ["subject", "description", "status", "priority", "assignee", "group", "tags", "requester"]


def _parse_datetime(value: str):
    value = (value or "").strip()
    if not value:
        return None
    for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%dT%H:%M:%S"):
        try:
            return datetime.strptime(value, fmt)
        except ValueError:
            continue
    return None


def normalize_tickets(rows: List[Dict[str, str]]) -> List[Dict[str, object]]:
    normalized: List[Dict[str, object]] = []
    for row in rows:
        item: Dict[str, object] = {str(key).strip().lower(): value for key, value in row.items()}
        for field in TEXT_FIELDS:
            if field in item:
                item[field] = str(item[field] or "").strip()
        for field in DATETIME_FIELDS:
            if field in item:
                item[field] = _parse_datetime(str(item[field] or ""))
        normalized.append(item)
    return normalized
