from __future__ import annotations
import re
from typing import Dict, Tuple

# Define keyword sets for categories and urgency
CATEGORY_KEYWORDS: Dict[str, list[str]] = {
    "Login/Access": [
        r"\blog[\s-]?in\b", r"\baccess\b", r"\bblocked\b", r"\bcan(?:not|'?t)\s+log",
        r"\bunable\s+to\s+log", r"\bsign[\s-]?in\b"
    ],
    "Password Reset": [
        r"\bpassword\b", r"\breset\b", r"\breset\s+link\b"
    ],
    "Billing": [
        r"\bbill(?:ing)?\b", r"\bcharge(?:d|s)?\b", r"\binvoice\b", r"\brefund\b", r"\bpayment\b", r"\bcard\b"
    ],
    "Pricing": [
        r"\bpricing\b", r"\bprice\b", r"\btier[s]?\b", r"\bplan[s]?\b"
    ],
    "Integration/API": [
        r"\bapi\b", r"\bintegrat(?:e|ion)\b", r"\bwebhook[s]?\b", r"\bcrm\b", r"\bsso\b"
    ],
    "Subscription/General": [
        r"\bsubscription\b", r"\bsubscribe\b", r"\bcancel\b", r"\btrial\b", r"\bgeneral\b", r"\bquery\b"
    ],
    "Account Verification": [
        r"\bverif(?:y|ication)\b", r"\b2fa\b", r"\botp\b"
    ]
}

URGENCY_KEYWORDS = [
    r"\burgent\b", r"\bimmediate\b", r"\basap\b", r"\bpriority\b", r"\bcritical\b", r"\bsevere\b",
    r"\bunable\s+to\s+log", r"\bblocked\b", r"\bdown\b"
]

def _find_first_category(text: str) -> str:
    t = text.lower()
    for cat, patterns in CATEGORY_KEYWORDS.items():
        for pat in patterns:
            if re.search(pat, t):
                return cat
    return "Other"

def _is_high_priority(text: str) -> bool:
    t = text.lower()
    return any(re.search(pat, t) for pat in URGENCY_KEYWORDS)

def tag_email(subject: str, body: str) -> Tuple[str, str]:
    """
    Returns: (category, priority)
    """
    combined = f"{subject or ''} {body or ''}"
    category = _find_first_category(combined)
    priority = "High" if _is_high_priority(combined) else "Normal"
    return category, priority
