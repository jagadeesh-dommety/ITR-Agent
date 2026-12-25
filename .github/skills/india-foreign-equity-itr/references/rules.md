# Research controls: Schedule FA, foreign income, Form 67 and corrections

This is a research checklist, not a current statement of law. Rules and Form 67 timing are AY-specific. Verify the statute, Rules, treaty, notified return/form, instructions and portal requirements for the taxpayer and year before applying any item below.

For online Form 67/ITR entry and Schedule FA CSV imports, also use `portal-workflow.md`; its steps are operational guidance and must be checked against the live AY portal.

## 1. Periods and classification

- Label each workpaper by FY, AY and any distinct foreign-asset reporting period.
- Confirm the exact period prescribed in the relevant AY instructions. Income/FTC and foreign-asset reporting periods can differ.
- Report gross foreign income under the correct Indian head; foreign tax is a separate potential credit, not a reduction of gross income.
- FSI generally summarizes income already included under its head; TR summarizes relief. Do not double count.
- Keep FSI when foreign income is already in Schedule OS: correct the head and report only the foreign-source component in FSI. If using Schedule OS Table 10 for section 234C timing, allocate receipts by actual dates and reconcile its total to OS; it is not extra income.

## 2. Schedule FA and foreign equity

If foreign-asset disclosure applies to the taxpayer and AY:

- Include each account/asset required for the entire prescribed period, including older lots still held and assets disposed of during that period if the form calls for them.
- Distinguish broker/custodial account balances from underlying shares.
- For equity compensation, obtain vest/release records for RSUs and purchase confirmations for ESPP or similar plans. Reconcile lots to broker holdings and sales.
- Classify each actual account using the AY form's table definitions. Do not report one custodial broker account again as a separate foreign bank account merely because it holds cash; use the bank-account table only for a genuinely separate reportable bank account.
- Record initial, peak and closing values using the AY-prescribed valuation and exchange-rate methods; retain rates, source dates and calculations.
- A2 whole-account balances (including cash/other assets) and A3 underlying securities are different measures. Keep an evidence-based bridge for cash, other assets, pending/unsettled transactions and valuation cutoffs; a difference is neither automatically an error nor automatically acceptable.
- Distinguish a transaction/acquisition date from a later broker posting or settlement date. For a purchase near the period boundary, use the original confirmation and current AY instructions to establish the acquisition date, ownership and closing treatment.
- Verify historical lot dates, units and initial values from original vest/purchase evidence where available. Aggregate balances or total cost basis may support an overall reconciliation but do not prove a lot-by-lot allocation; mark inferred rows/values provisional and list the evidence needed.
- Reconcile account-level income, dividends and proceeds without counting income twice.
- Check the current form's foreign-asset declarations and Schedule AL rules independently.
- For A2/A3 CSV import, download the template from the same current-AY schedule, preserve its exact schema and enum formats, and use the portal's row/column error table to diagnose skipped rows. A local CSV parse is not proof of successful import.

Do not assume the selected ITR form, residence-status reporting scope, valuation method or fields from a prior AY. Check the actual AY utility and instructions.

## 3. Income, FTC and Form 67

- Reconcile every foreign-income receipt and tax payment by date, source and currency for the relevant FY. Calendar-year broker tax forms may not match the return's FY.
- Verify the applicable exchange-rate rule separately for income and foreign tax. Record each payment's date, rate source/date, converted amount and rounding.
- Check current Form 67 requirement, AY, filing deadline, fields, declarations and attachments under the applicable Rule 128 and portal version.
- In the online form, distinguish the currency-conversion **Rate of Exchange** from any **DTAA rate** field. They serve different purposes; use the relevant Rule 128 conversion and the applicable treaty rate separately.
- Reconcile Form 67 with the correct income head, FSI and TR: country/source, gross income, eligible foreign tax, Indian tax attributable, treaty/statutory basis, relief cap and one consistent rounding convention.
- Confirm foreign tax is actually borne, documented and not refunded or disputed where those factors affect eligibility.
- Keep broker statements/certificates and a payment-level computation. An annual Form 1042-S or equivalent may be supplemental and may cover a different period.

## 4. Corrections, notices and payment

- Distinguish revised return, updated return, rectification and demand response; check current statutory windows, restrictions and tax effects for the exact AY.
- Use the official return utility and prefill. Never hand-edit a submitted return JSON.
- Recompute tax, interest, additional tax, relief, credits and challans in the current utility. Confirm the payment is credited to the right AY and schedule.
- Observe portal response and verification timelines; do not claim a response, payment or filing without evidence.

## 5. Black Money Act / disclosure schemes

Foreign-asset and undisclosed-income questions can carry significant consequences. Do not assume a threshold, exemption, valuation date, scheme window, immunity or treatment across years.

For any BMA or disclosure-scheme analysis:

1. Read the current statutory provisions, Rules, notifications, scheme text and official FAQs.
2. Distinguish statutory authority from helpdesk communications or secondary guidance.
3. Test asset disclosure separately from associated untaxed income.
4. Record the valuation method, period, aggregation and eligibility reasoning.
5. Refer material uncertainty or exposure to a qualified CA or tax lawyer.

## 6. Sources and reusable checks

Use the hierarchy of applicable Act/Rules/notifications, current AY forms and instructions, official circulars/FAQs, then secondary guidance. Record source title, provision/question, version/date and URL or local page reference.

At minimum, check:

- Correct ITR eligibility and filing route.
- Complete source inventory and every applicable schedule.
- Correct FY/CY periods.
- Gross foreign income and eligible foreign tax kept distinct.
- FA lots/transactions and broker balances reconciled.
- Form 67, FSI, TR and income-head totals tied.
- Tax, interest, credits, challans and final Part B totals recomputed.
- All unresolved items reflected in the verifier status.
