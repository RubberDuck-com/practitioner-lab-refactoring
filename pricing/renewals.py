"""Scheduled contract renewals. Historical contracts keep their arithmetic."""
from .grandfathering import contract_net
from .tax import contract_tax


def _tier_bps(tier: str) -> int:
    if tier == "partner":
        return 1750
    if tier == "member":
        return 1000
    return 0


def renewal_charge(contract):
    subtotal = contract["seats"] * contract["seat_price"]
    policy = contract.get("policy", "current")
    net = contract_net(policy, subtotal, _tier_bps(contract.get("account_tier", "standard")), contract.get("credit", 0))
    tax = 0
    if not contract.get("exempt", False):
        tax = contract_tax(policy, net, contract.get("rate", 2000))
    return {"charge_cents": tax + net, "tax_cents": tax}
