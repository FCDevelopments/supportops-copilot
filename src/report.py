from __future__ import annotations

import csv
from pathlib import Path
from typing import Dict, List


def write_outputs(rows: List[Dict[str, object]], summary: dict, output_dir: str) -> None:
    """Write all report outputs to the specified directory.

    Creates three files:
    - summary.csv: high-level metrics (ticket count, average age)
    - category_counts.csv: breakdown of tickets per category
    - report.md: human-readable markdown summary with recommended next actions

    Args:
        rows: categorized ticket rows (used for future per-row exports)
        summary: summary dict from summarize.py
        output_dir: path to the output directory (created if it doesn't exist)
    """
    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)  # create output dir if needed

    # --- summary.csv: top-level metrics ---
    summary_csv = out_dir / "summary.csv"
    with summary_csv.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["metric", "value"])
        writer.writeheader()
        writer.writerow({"metric": "ticket_count", "value": summary.get("ticket_count", 0)})
        writer.writerow({"metric": "avg_age_days", "value": f"{summary.get('avg_age_days', 0):.2f}"})

    # --- category_counts.csv: per-category breakdown ---
    categories_csv = out_dir / "category_counts.csv"
    with categories_csv.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["category", "count"])
        writer.writeheader()
        for category, count in summary.get("category_counts", {}).items():
            writer.writerow({"category": category, "count": count})

    # --- report.md: human-readable summary ---
    report_md = out_dir / "report.md"
    lines = [
        "# SupportOps Copilot Report",
        "",
        f"- Ticket count: {summary.get('ticket_count', 0)}",
        f"- Average age (days): {summary.get('avg_age_days', 0):.2f}",
        "",
        "## Category counts",
    ]

    # List each category and its ticket count
    for category, count in summary.get("category_counts", {}).items():
        lines.append(f"- {category}: {count}")

    lines.extend(["", "## Status counts"])

    # List each status and its ticket count
    for status, count in summary.get("status_counts", {}).items():
        lines.append(f"- {status}: {count}")

    # Recommended actions give the report practical value beyond raw numbers
    lines.extend([
        "",
        "## Recommended next actions",
        "- Review the highest-volume category for repeat root causes.",
        "- Inspect open and pending tickets for aging risk.",
        "- Use these counts to guide macros, docs, or automation opportunities.",
    ])

    report_md.write_text("\n".join(lines), encoding="utf-8")
