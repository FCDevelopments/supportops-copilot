from __future__ import annotations

import csv
from pathlib import Path
from typing import List, Dict

REQUIRED_COLUMNS = [
    "ticket_id",
    "subject",
    "description",
    "status",
    "priority",
    "created_at",
    "updated_at",
]


def load_tickets(path: str) -> List[Dict[str, str]]:
    csv_path = Path(path)
    if not csv_path.exists():
        raise FileNotFoundError(f"Input file not found: {csv_path}")

    with csv_path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        fieldnames = reader.fieldnames or []
        missing = [column for column in REQUIRED_COLUMNS if column not in fieldnames]
        if missing:
            raise ValueError(f"Missing required columns: {', '.join(missing)}")
        return [dict(row) for row in reader]
