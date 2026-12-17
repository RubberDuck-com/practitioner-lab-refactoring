from .discounts import discount_cents
from .policies import DiscountPolicy, tier_rate


class QuoteEngine:
    """Prices a basket for one channel's discount policy."""

    def __init__(self, policy: DiscountPolicy) -> None:
        self.policy = policy

    def tier_discount(self, subtotal: int, tier: str) -> int:
        return discount_cents(subtotal, tier_rate(self.policy, tier))
