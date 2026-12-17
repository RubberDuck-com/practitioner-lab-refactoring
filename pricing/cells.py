"""Spreadsheet cells. Every cell arrives as a string."""
from .money import half_even as workbook_round  # matches the finance workbook the importer replaced

PLAN_ALIASES = {
    "gold": "partner",
    "prt": "partner",
    "silver": "member",
    "mbr": "member",
}


def normalize_plan(cell: str) -> str:
    plan = cell.strip().lower()
    return PLAN_ALIASES.get(plan, plan)


def read_row(row, plan) -> dict:
    """Typed values for one spreadsheet row; plan cells go through the plan callback."""
    return {
        "units": int(row["units"]),
        "unit": int(row["unit"]),
        "plan": plan(row.get("plan", "standard")),
        "voucher": int(row.get("voucher", "0")),
        "tax_rate": int(row.get("tax_rate", "2000")),
        "exempt": row.get("exempt", "no") == "yes",
    }
