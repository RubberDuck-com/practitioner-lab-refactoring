"""Interactive quote endpoint. Amounts are expressed in integer cents."""
from .engine import QuoteEngine
from .policies import policy_for
from .tax import CurrentTax
from .vouchers import apply_voucher

_ENGINE = QuoteEngine(policy_for("web"))
_TAX = CurrentTax()


def quote(payload):
    subtotal = payload["quantity"] * payload["unit_cents"]
    tier_discount = _ENGINE.tier_discount(subtotal, payload.get("tier", "standard"))
    net = apply_voucher(subtotal - tier_discount, payload.get("voucher_cents", 0))
    tax = 0
    if not payload.get("tax_exempt", False):
        tax = _TAX.tax(net, payload.get("tax_bps", 2000))
    return {
        "subtotal_cents": subtotal,
        "discount_cents": subtotal - net,
        "tax_cents": tax,
        "total_cents": net + tax,
    }
