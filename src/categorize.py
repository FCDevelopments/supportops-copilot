from __future__ import annotations

from typing import Dict, List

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
    lowered = text.lower()
    for category, keywords in CATEGORY_RULES.items():
        if any(keyword in lowered for keyword in keywords):
            return category
    return "Other"


def categorize_tickets(rows: List[Dict[str, object]]) -> List[Dict[str, object]]:
    categorized: List[Dict[str, object]] = []
    for row in rows:
        item = dict(row)
        combined = f"{item.get('subject', '')} {item.get('description', '')}"
        item["category"] = categorize_row(combined)
        categorized.append(item)
    return categorized
