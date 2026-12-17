"""The plan catalog the web checkout shows."""

RATE_CARD = {
    "member": 1000,
    "partner": 1750,
    "nonprofit": 1500,
}

DISPLAY_NAMES = {
    "standard": "Standard",
    "member": "Member",
    "partner": "Partner",
    "nonprofit": "Registered nonprofit",
}


def display_name(plan: str) -> str:
    return DISPLAY_NAMES.get(plan, plan.title())
