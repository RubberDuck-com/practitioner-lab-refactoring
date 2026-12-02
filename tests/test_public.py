import unittest

from pricing.api import quote
from pricing.batch import price_row
from pricing.renewals import renewal_charge


class AdapterContracts(unittest.TestCase):
    def test_api_receipt(self):
        actual = quote({"quantity": 3, "unit_cents": 125, "tier": "member",
                        "voucher_cents": 25})
        self.assertEqual(actual, {"subtotal_cents": 375, "discount_cents": 63,
                                  "tax_cents": 62, "total_cents": 374})

    def test_batch_outputs_strings_and_accepts_exemption(self):
        actual = price_row({"units": "2", "unit": "100", "plan": "partner",
                            "exempt": "yes", "voucher": "10"})
        self.assertEqual(actual, {"net": "155", "tax": "0", "total": "155"})

    def test_legacy_renewal_truncates_fractional_tax(self):
        actual = renewal_charge({"seats": 1, "seat_price": 3, "policy": "legacy"})
        self.assertEqual(actual, {"charge_cents": 3, "tax_cents": 0})

    def test_api_credit_is_capped(self):
        actual = quote({"quantity": 1, "unit_cents": 50, "voucher_cents": 99})
        self.assertEqual(actual["total_cents"], 0)
        self.assertEqual(actual["discount_cents"], 50)


if __name__ == "__main__":
    unittest.main()
