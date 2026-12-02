"""Scheduled contract renewals. Historical tax rounding is contractual."""


def renewal_charge(contract):
    subtotal = contract["seats"] * contract["seat_price"]
    tier = contract.get("account_tier", "standard")
    if tier == "partner":
        tier_discount = (subtotal * 1750 + 5000) // 10000
    elif tier == "member":
        tier_discount = (subtotal * 1000 + 5000) // 10000
    else:
        tier_discount = 0
    net = max(0, subtotal - tier_discount - contract.get("credit", 0))
    tax_numerator = net * contract.get("rate", 2000)
    if contract.get("exempt", False):
        tax = 0
    elif contract.get("policy", "current") == "legacy":
        tax = tax_numerator // 10000
    else:
        tax = (tax_numerator + 5000) // 10000
    return {"charge_cents": tax + net, "tax_cents": tax}
