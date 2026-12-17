from typing import Callable

from .money import round_cents


def discount_cents(amount: int, rate_bps: int, rounding: Callable[[int], int] = round_cents) -> int:
    """The discount on amount at rate_bps, rounded to a whole cent."""
    return rounding(amount * rate_bps)
