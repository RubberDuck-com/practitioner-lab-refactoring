"""Discount exposure by tier for the monthly margin review."""
from ..catalog import RATE_CARD
from ..money import round_cents
from ..tiers import TIER_DISCOUNT_BPS


def discount_exposure(volume_by_tier: dict) -> dict:
    rates = dict(TIER_DISCOUNT_BPS)
    rates.update(RATE_CARD)
    return {tier: round_cents(cents * rates.get(tier, 0)) for tier, cents in sorted(volume_by_tier.items())}
