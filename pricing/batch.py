"""Legacy spreadsheet importer. Its input and output cells are strings."""
from .cells import normalize_plan, read_row, workbook_round
from .money import round_cents
from .tiers import tier_discount_bps
from .vouchers import apply_voucher


def price_row(row):
    cells = read_row(row, plan=normalize_plan)
    subtotal = cells["units"] * cells["unit"]
    discount = workbook_round(subtotal * tier_discount_bps(cells["plan"]))
    net = apply_voucher(subtotal - discount, cells["voucher"])
    tax = 0 if cells["exempt"] else round_cents(net * cells["tax_rate"])
    return {"net": str(net), "tax": str(tax), "total": str(net + tax)}
