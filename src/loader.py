from __future__ import annotations

import csv
from pathlib import Path
from typing import List, Dict

# Columns that must be present in the input CSV.
# If any are missing, we raise early rather than failing silently downstream.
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
    """Load a support ticket CSV export and return a list of row dicts.

    Args:
        path: path to the CSV file to load

    Returns:
        list of dicts, one per ticket row

    Raises:
        FileNotFoundError: if the file does not exist at the given path
        ValueError: if required columns are missing from the CSV header
    """
    csv_path = Path(path)

    # Fail fast with a clear message if the file isn't there
    if not csv_path.exists():
        raise FileNotFoundError(f"Input file not found: {csv_path}")

    with csv_path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)

        # Check that all required columns exist in the header row
        fieldnames = reader.fieldnames or []
        missing = [column for column in REQUIRED_COLUMNS if column not in fieldnames]
        if missing:
            raise ValueError(f"Missing required columns: {', '.join(missing)}")

        # Read all rows into a list of plain dicts for easy downstream processing
        return [dict(row) for row in reader]
