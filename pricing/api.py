"""Interactive quote endpoint. Amounts are expressed in integer cents."""


def quote(payload):
    subtotal = payload["quantity"] * payload["unit_cents"]
    tier = payload.get("tier", "standard")
    if tier == "member":
        discount_rate = 1000
    elif tier == "partner":
        discount_rate = 1750
    else:
        discount_rate = 0

    tier_discount = (subtotal * discount_rate + 5000) // 10000
    voucher = payload.get("voucher_cents", 0)
    net = max(0, subtotal - tier_discount - voucher)
    tax = 0
    if not payload.get("tax_exempt", False):
        tax = (net * payload.get("tax_bps", 2000) + 5000) // 10000
    return {
        "subtotal_cents": subtotal,
        "discount_cents": subtotal - net,
        "tax_cents": tax,
        "total_cents": net + tax,
    }
