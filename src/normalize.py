from __future__ import annotations

from datetime import datetime
from typing import Dict, List

# Fields that should be parsed from string into datetime objects
DATETIME_FIELDS = ["created_at", "updated_at"]

# Fields that should be treated as plain text and stripped of whitespace
TEXT_FIELDS = ["subject", "description", "status", "priority", "assignee", "group", "tags", "requester"]


def _parse_datetime(value: str):
    """Attempt to parse a datetime string using common export formats.

    Returns a datetime object on success, or None if the value is blank
    or doesn't match any expected format. This avoids crashing on messy
    or partially-populated date fields.
    """
    value = (value or "").strip()
    if not value:
        return None

    # Try the two most common formats found in support tool exports
    for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%dT%H:%M:%S"):
        try:
            return datetime.strptime(value, fmt)
        except ValueError:
            continue

    # Return None rather than crashing — caller should handle missing dates
    return None


def normalize_tickets(rows: List[Dict[str, str]]) -> List[Dict[str, object]]:
    """Normalize raw ticket rows for consistent downstream processing.

    Steps:
    - lowercase and strip all column names
    - strip leading/trailing whitespace from text fields
    - parse datetime fields into datetime objects (or None if unparseable)

    Args:
        rows: raw rows from the CSV loader

    Returns:
        list of cleaned and normalized row dicts
    """
    normalized: List[Dict[str, object]] = []

    for row in rows:
        # Normalize all keys to lowercase stripped strings so downstream
        # code doesn't have to worry about casing or extra spaces in headers
        item: Dict[str, object] = {str(key).strip().lower(): value for key, value in row.items()}

        # Strip whitespace from all text fields to prevent ghost-space issues
        for field in TEXT_FIELDS:
            if field in item:
                item[field] = str(item[field] or "").strip()

        # Convert date strings to datetime objects so we can do time math later
        for field in DATETIME_FIELDS:
            if field in item:
                item[field] = _parse_datetime(str(item[field] or ""))

        normalized.append(item)

    return normalized
