from .money import round_cents, truncate


class TaxRule:
    def tax(self, net: int, rate_bps: int) -> int:
        return round_cents(net * rate_bps)


class CurrentTax(TaxRule):
    """Tax rounded to the nearest cent, ties up."""


class LegacyTax(TaxRule):
    """Pre-2020 contracts truncate fractional tax cents."""

    def tax(self, net: int, rate_bps: int) -> int:
        return truncate(net * rate_bps)


def tax_rule_for(policy: str) -> TaxRule:
    if policy == "legacy":
        return LegacyTax()
    return CurrentTax()


def contract_tax(policy: str, net: int, rate_bps: int) -> int:
    rule: TaxRule = tax_rule_for(policy)
    return rule.tax(net, rate_bps)
