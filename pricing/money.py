"""Integer-cent arithmetic. Rates are basis points: 10,000 is 100%."""

BPS = 10000


def half_up(numerator: int, denominator: int = BPS) -> int:
    """Nearest integer to numerator / denominator, ties rounded up (non-negative inputs)."""
    return (numerator * 2 + denominator) // (denominator * 2)


def half_even(numerator: int, denominator: int = BPS) -> int:
    """Nearest integer to numerator / denominator, ties to the even neighbour."""
    quotient, remainder = divmod(numerator, denominator)
    twice = remainder * 2
    if twice > denominator or (twice == denominator and quotient % 2 == 1):
        quotient += 1
    return quotient


def truncate(numerator: int, denominator: int = BPS) -> int:
    return numerator // denominator


# The house rounding rule.
round_cents = half_up
