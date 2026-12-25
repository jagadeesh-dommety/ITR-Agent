# Schedule map and filing-ready return packet

The schedule names/fields below are a planning map, not a substitute for the exact ITR form for the chosen AY. Check the official form and utility.

| Return area | Typical content / controls |
|---|---|
| Part A - General | Taxpayer, status, filing section, audit and bank details. Source from verified records. |
| Part A - Other / employer / business details | Only as applicable to the selected form and AY. |
| Salary | Employer-wise salary, allowances/exemptions, perquisites, deductions, TDS; match Form 16 and AIS. |
| House Property | Property-wise rent, taxes, interest, ownership share, loss and set-off. |
| Business/Profession | Presumptive or regular income, audit information, expenses, depreciation, balance sheet/P&L, losses. |
| Capital Gains | Asset-wise transfers, proceeds, cost, improvement, indexation/exemptions where permitted, holding period and tax rate. |
| Other Sources | Interest, dividend, family pension, winnings and other income; gross receipts and withholding are separate. |
| Chapter VI-A deductions | Eligible deduction-wise amounts and evidence; apply regime restrictions and caps. |
| Loss schedules | Current/brought-forward loss by head/year; check restrictions and timely-return conditions. |
| Schedule TDS/TCS/IT | Credits by deductor/collector and challans; reconcile to 26AS/AIS and avoid duplicate claims. |
| FSI | Foreign-source income country-wise and head-wise, foreign tax and relief; no double counting of income already reported under its head. |
| TR | Country-wise relief summary tied to FSI/Form 67 and the applicable treaty/statutory basis. |
| FA | Foreign asset/account disclosures for exact prescribed period, with ownership/status, income and proceeds as requested. |
| AL / other disclosures | Fill only if triggered by current AY instructions; don't infer threshold from an older year. |
| Part B-TI | Total income by head, loss set-off, deductions, total income; recompute from schedules. |
| Part B-TTI | Tax on total income, rebate, surcharge/cess, relief, interest/fee, taxes paid, balance payable/refund. |

## Required cross-footings

- Gross income in source records → correct head/schedule → Part B-TI.
- Deduction/loss schedules → Part B-TI and taxable income.
- TDS/TCS/advance tax/challans → tax-credit schedules → Part B-TTI.
- Foreign income in its head schedule → FSI → TR/relief → Form 67 where FTC is claimed.
- Schedule FA values must be supported independently; don't add FA assets as current income a second time. Classify genuine bank accounts, custodial accounts and underlying securities using the current AY tables without duplicating an account. Reconcile A2 whole-account balances (including cash/other assets) to A3 security/lot values with a documented bridge; do not expect direct equality.
- Part B-TTI's balance payable/refund must equal total tax and interest less eligible credits and payments.
- Cross-foot detailed tax and interest fields to their computed totals under the current form; investigate stale zeros or conflicting totals even when the final balance is zero.

## Required coverage matrix before verifier handoff

Use one row per actual return section/schedule in the selected AY utility, including schedules not listed in this generic map.

| AY form section/schedule | Applicable? | Status | Amount/entry or reason N/A | Source file/page/row | Reconciliation / open item |
|---|---|---|---|---|---|

Allowed statuses: `pending evidence`, `prepared`, `verified`, or `not applicable` (with a reason). Keep a separate document matrix by source and period, mapped to affected schedules. A blank is not equivalent to zero or N/A.

Handoff to the verifier includes both matrices, the official utility draft or field-entry sheet, all supporting workpapers, tax calculation, and script logs/limitations. If any applicable section remains pending evidence, mark the overall filing `Not verified`; the reviewer can still identify issues in the available scope but cannot certify completeness.

## Final packet format

1. Return identity: AY, ITR form/version, filing section, regime, e-filing route and deadline.
2. One-row-per-source income reconciliation with source reference and head of income.
3. One-row-per-deduction, tax credit, foreign asset, and relevant transaction.
4. Schedule-to-ITR field entry sheet, including formulas and provenance.
5. Tax calculation and payment-credit bridge.
6. Foreign income/FTC/Form 67 subpacket, if applicable.
7. Open-items register; no unsupported defaults.
8. Independent verification report and user approval record.
9. Official utility-generated draft, then submitted-return acknowledgement and verification status only after actual filing.
