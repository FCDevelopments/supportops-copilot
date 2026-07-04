from src.summarize import build_summary


def test_build_summary_counts_categories_and_statuses() -> None:
    rows = [
        {"category": "Login / Access", "status": "open", "created_at": None},
        {"category": "Login / Access", "status": "pending", "created_at": None},
        {"category": "Billing / Payments", "status": "solved", "created_at": None},
    ]
    summary = build_summary(rows)
    assert summary["ticket_count"] == 3
    assert summary["category_counts"]["Login / Access"] == 2
    assert summary["status_counts"]["solved"] == 1
