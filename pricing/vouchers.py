def apply_voucher(amount: int, voucher: int) -> int:
    """Subtract a flat voucher; the result never goes below zero."""
    return max(0, amount - voucher)


def applied_voucher(amount: int, voucher: int) -> int:
    return min(amount, voucher)
