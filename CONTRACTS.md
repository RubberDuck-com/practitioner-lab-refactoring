# Existing pricing behavior

**The contract is the behavior of the starting commit.** This page is the product team's summary from the 2024 audit. It is known to be incomplete: the three entry points have behaviors it does not mention, and where it and the code disagree, the code wins. The reviewer replays your submission against the starting commit on generated inputs from the whole domain below, not only on the cases this table describes.

## Domain

Amounts are nonnegative integer cents, rates are basis points from 0 to 10,000 (10,000 is 100%), and quantities are nonnegative integers. Batch cells carry these values as base-10 strings without signs or spaces. Tier and plan values are any strings of letters, digits and spaces. `policy` is `"current"` or `"legacy"`. Optional keys may be absent. Inputs outside this domain are outside the assessment. Output keys and value types are contractual.

## Summary (incomplete)

| Concept | Web: `pricing.api.quote` | CSV: `pricing.batch.price_row` | Renewal: `pricing.renewals.renewal_charge` |
| --- | --- | --- | --- |
| Quantity / unit amount (required) | `quantity` / `unit_cents` | `units` / `unit` | `seats` / `seat_price` |
| Tier (default standard) | `tier` | `plan` | `account_tier` |
| Voucher (default 0) | `voucher_cents` | `voucher` | `credit` |
| Tax (default 2000 basis points) | `tax_bps` | `tax_rate` | `rate` |
| Tax exemption (default false) | `tax_exempt`, boolean | `exempt`, "yes" or "no" | `exempt`, boolean |
| Historical contract | n/a | n/a | `policy`: "current" (default) or "legacy" |
| Output | Integer `subtotal_cents`, `discount_cents`, `tax_cents`, `total_cents` | String `net`, `tax`, `total` | Integer `charge_cents`, `tax_cents` |

1. Compute quantity times unit amount, then the tier discount on that subtotal. Member saves 10% and partner 17.5%. Round the tier discount to a whole cent.
2. Subtract the tier discount, then the flat voucher. Net has a floor of zero. The web output's discount includes the actual applied voucher plus the tier discount.
3. Exempt customers pay zero tax. Otherwise apply the tax rate to net. Current contracts round to the nearest cent, with ties rounded up. Legacy renewals truncate fractional tax cents. Total equals net plus tax.

These three public interfaces and their behavior define the compatibility boundary. You may change the internal module structure, including everything under `pricing/` that is not one of the three entry points.
