from __future__ import annotations

from collections import Counter
from datetime import datetime
from typing import Dict, List


def build_summary(rows: List[Dict[str, object]]) -> dict:
    """Compute summary statistics across all categorized ticket rows.

    Calculates:
    - total ticket count
    - count per category (e.g. Login / Access: 5)
    - count per status (e.g. open: 3, solved: 2)
    - average ticket age in days (based on created_at vs now)

    Args:
        rows: categorized ticket rows from categorize.py

    Returns:
        dict with ticket_count, category_counts, status_counts, avg_age_days
    """
    now = datetime.now()

    # Use Counter for clean, readable frequency counting
    category_counts: Counter = Counter()
    status_counts: Counter = Counter()
    age_days: List[float] = []

    for row in rows:
        # Count how many tickets fall into each category
        category_counts[str(row.get("category", "Other"))] += 1

        # Count how many tickets are in each status
        status_counts[str(row.get("status", "unknown"))] += 1

        # Calculate age only for tickets that have a parseable created_at date
        created_at = row.get("created_at")
        if created_at is not None:
            # max() prevents negative values if a timestamp is slightly in the future
            age_days.append(max((now - created_at).days, 0))

    # Avoid division by zero if no tickets have valid dates
    avg_age_days = sum(age_days) / len(age_days) if age_days else 0.0

    return {
        "ticket_count": len(rows),
        "category_counts": dict(category_counts),
        "status_counts": dict(status_counts),
        "avg_age_days": avg_age_days,
    }
