"""2019 single-module pricing (superseded)."""

RATES = {"member": 1000, "partner": 1750, "nonprofit": 1500}


def price(quantity, unit_cents, tier="standard", voucher=0, tax_bps=2000, exempt=False, legacy=False):
    subtotal = quantity * unit_cents
    discount = (subtotal * RATES.get(tier, 0) + 5000) // 10000
    net = max(0, subtotal - discount - voucher)
    if exempt:
        tax = 0
    elif legacy:
        tax = net * tax_bps // 10000
    else:
        tax = (net * tax_bps + 5000) // 10000
    return {"net": net, "tax": tax, "total": net + tax}
