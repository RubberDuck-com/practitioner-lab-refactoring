"""Tier discounts in basis points, shared by every pricing channel."""

TIER_DISCOUNT_BPS = {
    "member": 1000,
    "partner": 1750,
}


def tier_discount_bps(tier: str) -> int:
    return TIER_DISCOUNT_BPS.get(tier, 0)
