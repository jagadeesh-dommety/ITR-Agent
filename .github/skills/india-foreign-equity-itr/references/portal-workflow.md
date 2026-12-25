# Online ITR and Form 67 workflow

This is a reusable preparation checklist, not a substitute for the current AY instructions. Portal labels, required fields, validations, upload formats and deadlines can change. Confirm them in the live portal and the applicable AY form/instructions before submitting.

## Form 67

1. Confirm the Assessment Year is the year in which the foreign income is taxable. Reconcile the Form 67 figures with that year's return; do not use the broker statement's calendar-year total without reconciling it to the income financial year.
2. In Part A, enter each applicable country/source row: gross foreign income, foreign tax paid, the required exchange-rate information, Indian tax payable on that income, relief claimed, and the applicable statutory/treaty basis.
3. Keep the **Rate of Exchange** separate from the **DTAA rate**. The first converts foreign-currency amounts under the applicable Rule 128 method; the DTAA rate is the treaty rate for the relief entry. Do not enter a treaty percentage in the exchange-rate field.
4. Use the correct income head and only the foreign-source amount. For a foreign dividend included in Schedule OS, FSI/Form 67 should identify the corresponding foreign dividend; do not report the income a second time under another head.
5. Complete Part B and any refund/dispute questions from evidence and current form instructions. A foreign refund/credit question concerns an actual refund or credit by the foreign tax authority, not the Indian FTC claimed in the return.
6. Attach the documents required by the current portal/form. Broker statements covering the relevant receipts and withholding support the claim; a payment-level computation is a useful reconciliation workpaper. Treat annual foreign tax certificates as supplemental if their period differs from the Indian FY. Follow current file-type and size limits.
7. Review the preview, AY, income/tax totals, exchange-rate and treaty fields, declarations, and attachment list. Submit and complete the prescribed verification; retain the acknowledgment and a copy of the submitted form. Confirm the filed form and receipt in the portal; an ITR JSON or draft/success screen is not evidence that Form 67 was filed for the correct AY.
8. When using a ZIP, place the intended source documents at the archive root, omit hidden operating-system files and nested clutter, and confirm the submitted Form 67 lists the attachment. A successful upload indicator alone is not proof that the correct documents were attached.

Best practice is to submit Form 67 before the related ITR when the portal and filing timeline allow it. Verify the current Rule 128 timing requirement for the filing route and AY.

## Schedule OS, FSI and TR in the online return

- Enter gross foreign dividends, before foreign withholding, in the applicable Schedule OS dividend line. Use the special dividend line only when the facts meet that line's definition.
- Schedule FSI is a **recap of foreign-source income already included under the relevant head**; it is not an additional income schedule. Keep the schedule, remove an incorrect head classification, and report the foreign dividend under Other Sources when that is its correct head. Do not copy domestic dividends into the foreign-income amount.
- Schedule TR summarizes country-wise foreign tax and relief. Reconcile it to FSI and Form 67; answer foreign refund/credit questions based on an actual foreign-authority refund or credit during the period specified by the form.
- If the portal offers Schedule OS Table 10 for accrual/receipt timing and the taxpayer seeks the section 234C quarterly computation benefit, allocate income by actual accrual/receipt dates. Table 10 is a timing breakdown, not additional income; its total must reconcile to Schedule OS. Use AIS or source statements for Indian dividend dates where available.
- Make one rounding convention consistent across OS, FSI, TR, Form 67 and the supporting computation. Let the current utility calculate tax and interest after all schedules are complete.

## Online revised-return preparation

1. Start with a fresh prefill for the correct AY and the correct ITR form. If revising, select the revised-return route only when legally available, enter the original-return details, and treat the revised filing as a complete replacement return.
2. Review Part A-General, residency and tax-regime choices, then review every relevant schedule. Preserve correct prefilled information; change only supported items and do not delete schedules merely because income is also summarized elsewhere.
3. Review salary, house property, capital gains, other sources, deductions, loss schedules, tax-credit schedules, FSI, TR and FA as applicable. If foreign shares were not sold, do not report sale proceeds; still report the holdings when required by Schedule FA.
4. Reconcile Schedule FA by account and asset type. Use the current AY definitions for A1 bank accounts, A2 custodial accounts and A3 underlying interests; do not duplicate one broker account in A1 and A2. Include each required lot held during the prescribed period, not just current-period acquisitions.
5. Bridge A2 full account values (including cash/other assets) to A3 security/lot values using statements and transaction evidence. Explain cash, other assets, pending/unsettled purchases and valuation cutoffs; do not assume the totals should match. Verify historical lot dates and initial values from original confirmations where available; label reconstructions and their evidence gaps.
6. Save drafts, validate after schedule groups, inspect recalculated Part B totals, and compare them with the workpaper. Cross-foot detailed tax/interest components to their totals under the current form; a zero balance does not establish internal consistency. Recalculate in the official utility or obtain review if fields conflict—do not accept a stale value or hand-edit JSON. Enter self-assessment tax in Schedule IT only after payment and portal credit for the correct AY are confirmed.
7. Use the online flow when it supports the required schedule and row counts. If it cannot reliably handle the return, use the current official offline utility and its generated JSON. Never hand-edit the filed return JSON.
8. Preview the entire return, resolve validation errors, verify tax/interest/credit/challan figures against source records and the utility computation, submit, and complete e-verification within the current deadline.

## Schedule FA CSV imports

- Download the CSV template from the **same Schedule FA table and current AY portal flow** where the upload will occur. Do not build a template from memory, reuse a template from another table/AY, or assume the visible header alone describes all accepted values.
- Preserve the downloaded header names, order, column count, delimiters, blank columns and date/number conventions exactly. Do not add or drop a trailing empty column unless the downloaded template specifies it. Keep account identifiers as text so leading zeros are preserved.
- Use the exact accepted country selection/code and status/nature values. Do not combine a code and country label when the template asks for the code alone. Example encodings seen in one ITR schema include US country code `2`, beneficial-owner status `BENEFICIAL_OWNER`, and dividend nature `D`; confirm the current template's expected values rather than assuming they apply to another AY or field.
- A2 is generally one row per custodial account; A3 is generally one row per reportable equity/debt interest or acquisition lot, as required by that AY's form. Reconcile row counts and financial totals to the workpaper before upload.
- A successful import validates neither the source data nor historical lot allocation. Confirm each imported lot and value has provenance; keep unsupported reconstructions on the open-items list.
- If the portal returns a row-skip error, open its row/column error table and fix the indicated fields. A generic key such as `common.errors.csv_row_skip` means a row was skipped; it does not identify the bad value. Use the fresh template and exact displayed validation details rather than repeatedly guessing formats.
- Validate the resulting CSV locally (row count, column count, dates, numeric values and totals). A local parse check does not prove portal acceptance; confirm the portal imported all intended rows and review them in Schedule FA before filing.
