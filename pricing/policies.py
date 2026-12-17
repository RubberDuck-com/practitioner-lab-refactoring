"""Discount policies: which tier rate a channel applies."""
from .catalog import RATE_CARD as PLAN_RATES
from .tiers import tier_discount_bps


class DiscountPolicy:
    def rate_bps(self, tier: str) -> int:
        return 0


class TierTablePolicy(DiscountPolicy):
    def rate_bps(self, tier: str) -> int:
        return tier_discount_bps(tier)


class RateCardPolicy(DiscountPolicy):
    def rate_bps(self, tier: str) -> int:
        return PLAN_RATES.get(tier, 0)


class NoDiscountPolicy(DiscountPolicy):
    """Internal re-quotes (support goodwill) never discount."""


def tier_rate(policy: DiscountPolicy, tier: str) -> int:
    return policy.rate_bps(tier)


def policy_for(channel: str) -> DiscountPolicy:
    if channel in ("web", "partner_portal"):
        return RateCardPolicy()
    if channel == "internal":
        return NoDiscountPolicy()
    return TierTablePolicy()
