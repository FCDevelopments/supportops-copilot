from __future__ import annotations

from collections import Counter
from datetime import datetime
from typing import Dict, List


def build_summary(rows: List[Dict[str, object]]) -> dict:
    now = datetime.now()
    category_counts = Counter()
    status_counts = Counter()
    age_days = []

    for row in rows:
        category_counts[str(row.get("category", "Other"))] += 1
        status_counts[str(row.get("status", "unknown"))] += 1
        created_at = row.get("created_at")
        if created_at is not None:
            age_days.append(max((now - created_at).days, 0))

    avg_age_days = sum(age_days) / len(age_days) if age_days else 0.0

    return {
        "ticket_count": len(rows),
        "category_counts": dict(category_counts),
        "status_counts": dict(status_counts),
        "avg_age_days": avg_age_days,
    }
