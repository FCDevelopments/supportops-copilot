from src.categorize import categorize_row


def test_categorize_login_issue() -> None:
    assert categorize_row("user cannot login to vpn") == "Login / Access"


def test_categorize_billing_issue() -> None:
    assert categorize_row("refund requested for duplicate charge") == "Billing / Payments"
