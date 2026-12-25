# Foreign income, Schedule FA, FSI/TR and Form 67 controls

Use this whenever an Indian return includes foreign income, foreign tax credit, or foreign financial assets. All legal rules, treaty language, schedules, rates and deadlines must be verified for the exact AY and taxpayer status.

For the complete payment-to-Form 67 and ITR-U workflow, private workpaper file list, CSV templates and validation gates, see `form67-itr-u-end-to-end-runbook.md`.

## Period and classification

- Income schedules and foreign tax credit normally follow the relevant financial year. Schedule FA's prescribed reporting period may instead be the calendar year. Read the selected AY's instructions and use the exact period stated there.
- Report gross foreign receipts under the correct Indian head of income. Foreign withholding is not a reduction of gross income; it is considered separately for relief.
- FSI is a country/source/head recap, not a second inclusion of the same income. TR summarizes relief. Reconcile all three to the head schedule.
- Report foreign assets/accounts when required by the taxpayer's residence status and the year-specific law/form. Capture ownership/beneficial interest, joint ownership, opening date, peak/closing values, income and proceeds exactly as prescribed. Include assets held any time during the prescribed period, including sold assets if the form calls for them.

## Exchange-rate evidence

Do not hardcode a generic conversion date. Identify the applicable statutory rule for the income and for the foreign tax; the dates/rules can depend on income type and tax event. Save the rate source, rate date, currency, rate, converted amount, and rounding convention per payment. Use the same supported numbers in the return schedules and Form 67.

## Form 67 preparation and verification

For each claim, assemble a payment-level evidence table and map its totals to the current AY's Form 67. Typical data points to reconcile are country/source, income head and gross foreign income, foreign tax paid/withheld, Indian tax payable on that income, credit claimed and statutory/treaty basis (including the article and rate where the form asks). Verify the actual Part/field names in the applicable Form 67 version.

Also check any declarations about foreign-tax refunds/credits and taxes under dispute, where the applicable form asks. A disputed or refunded amount may not qualify. For each claim, assemble:

| Field | Evidence / control |
|---|---|
| AY and filing date | Correct AY for the income included in the return; verify current Rule 128 timing, including amended/updated return case; retain the portal-filed copy/acknowledgment, since ITR data alone does not prove Form 67 filing |
| Country and source | Broker/employer/bank document and source-country designation |
| Income head and amount | Gross income translated under applicable rule; agrees to the return head and FSI |
| Foreign tax paid/withheld | Payment-level certificate/statement; distinguish actual tax from fees or refundable withholding |
| Tax conversion | Applicable conversion rule and rate date/source recorded |
| Indian tax attributable | Recompute using current-year Indian tax treatment; it cannot exceed the allowable Indian tax attributable to that income |
| Relief basis | Treaty section/article or domestic-law basis, rate and cap; check tax is eligible and not disputed/refunded |
| Supporting documents | Foreign tax statement/certificate, broker detail and computation; confirm portal's current attachment requirements |
| Totals and rounding | Form 67, FSI and TR totals tie; no duplicate or unsupported credit |

Form 67 supports an FTC claim; it does not report income in place of the return. Check the current statutory deadline before preparing or filing, especially for revised/updated returns. Do not claim a credit merely because tax was withheld: confirm eligibility, proof, treaty cap, Indian tax attributable, and absence of refund/dispute.

## Schedule FA workpaper, when applicable

For each account/asset, preserve a ledger with:

- Legal owner/beneficial owner, country, institution/entity and asset type.
- Acquisition/opening date, holding interval, units, opening/peak/closing values for the instructed period.
- Income credited and gross proceeds, where the form asks.
- Source document, valuation date/market quote, currency conversion date/rate and calculation.
- Carry-forward/sale treatment from prior years.

Do not substitute account balance for asset value or vice versa. A custodial account and underlying shares can have distinct form lines; follow the official form instructions and avoid double counting in income/tax calculations. Reconcile A2 whole-account value (including cash/other assets) to A3 securities/lots with a source-based bridge; do not expect direct equality. Keep original evidence for each lot's date, units and initial value—an aggregate balance or cost basis alone cannot validate a lot-by-lot allocation.

## Do not assume

- That every foreign tax withheld qualifies for FTC.
- That every foreign asset is reportable for every residence category.
- That the account's calendar-year dividend total equals the FY foreign income amount.
- That a treaty article/rate, exemption threshold, exchange-rate date, or Form 67 due date carries over from a previous AY.
- That filing Form 67 alone cures a return's missing income or asset disclosure.
