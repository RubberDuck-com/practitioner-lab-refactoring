"""Legacy spreadsheet importer. Its input and output cells are strings."""


def price_row(row):
    subtotal = int(row["units"]) * int(row["unit"])
    tier = row.get("plan", "standard")
    rates = {"member": 1000, "partner": 1750}
    discount = (subtotal * rates.get(tier, 0) + 5000) // 10000
    after_discount = subtotal - discount
    voucher = int(row.get("voucher", "0"))
    net = after_discount - min(after_discount, voucher)
    if row.get("exempt", "no") == "yes":
        tax = 0
    else:
        tax = (net * int(row.get("tax_rate", "2000")) + 5000) // 10000
    return {"net": str(net), "tax": str(tax), "total": str(net + tax)}
