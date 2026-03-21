from __future__ import annotations

from typing import Dict, List

# Rule-based category definitions.
# Each key is the category name; each value is a list of keywords to match against
# the combined subject + description text. The first matching category wins.
# To add new categories or keywords, extend this dict — no other code needs to change.
CATEGORY_RULES = {
    "Login / Access": ["login", "password", "mfa", "sign in", "access"],
    "Billing / Payments": ["billing", "invoice", "refund", "charge", "payment"],
    "Device / Hardware": ["laptop", "device", "hardware", "monitor", "keyboard"],
    "Network / Connectivity": ["wifi", "network", "vpn", "internet", "connect"],
    "Software / Bug": ["bug", "crash", "error", "issue", "broken"],
    "How-To / Training": ["how to", "training", "instructions", "guide"],
    "Account / Provisioning": ["account", "provision", "onboard", "offboard"],
}


def categorize_row(text: str) -> str:
    """Assign a category to a single ticket based on keyword matching.

    Checks the combined subject + description text against each category's
    keyword list. Returns the first matching category, or "Other" if none match.

    Args:
        text: combined subject and description text for one ticket

    Returns:
        category name string
    """
    lowered = text.lower()  # case-insensitive matching

    for category, keywords in CATEGORY_RULES.items():
        # Check if any keyword from this category appears in the ticket text
        if any(keyword in lowered for keyword in keywords):
            return category

    # Default category for tickets that don't match any rule
    return "Other"


def categorize_tickets(rows: List[Dict[str, object]]) -> List[Dict[str, object]]:
    """Apply category rules to every ticket in the dataset.

    Combines the subject and description fields for each ticket, then
    runs the text through categorize_row() and stores the result as
    a new "category" field.

    Args:
        rows: normalized ticket rows from normalize.py

    Returns:
        same rows with a new "category" key added to each
    """
    categorized: List[Dict[str, object]] = []

    for row in rows:
        item = dict(row)  # copy so we don't mutate the original

        # Combine subject and description for a broader keyword match surface
        combined = f"{item.get('subject', '')} {item.get('description', '')}"
        item["category"] = categorize_row(combined)

        categorized.append(item)

    return categorized
