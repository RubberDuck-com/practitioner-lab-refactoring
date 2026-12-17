"""Contracts signed before the 2020 repricing keep their original arithmetic."""
from .discounts import discount_cents


class NetRule:
    def net(self, subtotal: int, discount_bps: int, credit: int) -> int:
        discounted = subtotal - discount_cents(subtotal, discount_bps)
        return max(0, discounted - credit)


class DiscountThenCredit(NetRule):
    """Current contracts: tier discount first, then the account credit."""


class CreditThenDiscount(NetRule):
    """Pre-2020 contracts applied the account credit before the tier discount."""

    def net(self, subtotal: int, discount_bps: int, credit: int) -> int:
        base = max(0, subtotal - credit)
        return base - discount_cents(base, discount_bps)


def net_rule_for(policy: str) -> NetRule:
    if policy == "legacy":
        return CreditThenDiscount()
    return DiscountThenCredit()


def contract_net(policy: str, subtotal: int, discount_bps: int, credit: int) -> int:
    rule: NetRule = net_rule_for(policy)
    return rule.net(subtotal, discount_bps, credit)
