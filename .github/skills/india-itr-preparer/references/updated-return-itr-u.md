# Updated return (ITR-U): preparation and eligibility checklist

This is a screening workflow, not a legal opinion. The statute, section numbering, window, additional-tax rate, form, restrictions and portal behavior can change. Verify the applicable Act/Rules, AY instructions and current utility before concluding an ITR-U is available.

For the detailed old-to-new bridge, Form 67 coordination, private file set, CSV templates and staged validations, see `form67-itr-u-end-to-end-runbook.md`.

## 1. Establish the exact correction

Record:

- FY/AY and every return already filed for that AY (original, belated, revised, updated), filing dates, acknowledgements and processing status.
- What was omitted or wrong: income, deduction, loss, asset disclosure, tax credit, tax payment or other field.
- Whether the proposed change increases tax payable, changes a refund, changes a loss, or affects carry-forwards.
- Any notice, assessment, reassessment, rectification, appeal, search, survey, requisition, prosecution, or specified third-party/treaty information received.
- The exact AY deadline and the statutory version that applies.

Prefer the ITR JSON/downloaded return, computation and processing intimation for every filed version. Keep acknowledgements and identifiers in private working files, not in chat or generic deliverables.

## 2. Screen legal availability before computing

Check the current provision for the relevant AY and record the exact subsection/proviso, official source, date/version, and conclusion. In particular, test:

- The filing window and whether the taxpayer is within it.
- Whether the updated return would increase tax payable as required; an ITR-U is generally not a way to reduce tax or obtain/increase a refund.
- Whether it would report or increase a loss, or alter a carry-forward in a prohibited way.
- Whether a search, requisition, survey, assessment/reassessment/recomputation/revision, prosecution, notice, or specified information triggers a statutory exclusion or changes the available route.
- Whether another updated return or other prior filing affects eligibility.
- Whether the requested change is barred or better handled through another route (revised return, rectification, appeal, notice response, or no available correction route).

These are screening categories, not an exhaustive statement of current law. Do not infer the result from a generic checklist; read the exact law and current utility for that AY. If a statutory bar is plausible or a deadline is close, mark the matter `Question`/`Blocker` and recommend a CA/tax lawyer.

## 3. Obtain the right source documents

For each AY under consideration request or inventory:

- All filed ITRs and computations, acknowledgements, processed intimations and tax-payment schedule.
- AIS/TIS, Form 26AS, Form 16/16A, bank/broker/employer statements, invoices, certificates and transaction evidence for the affected income.
- TDS/TCS, advance-tax and self-assessment-tax challans; tax-credit mismatches or prior rectification responses.
- Form 67 and foreign-tax proof if FTC is claimed; verify Form 67 timing and correct AY separately.
- Prior-year returns/intimations needed to support losses or credits carried forward.
- The complete notice/order and response history if any proceeding exists.
- Foreign asset statements and transactions for every Schedule FA period in scope if an asset disclosure is corrected.

Request only documents relevant to the specific omission. Do not request identity scans, credentials, OTPs, or bank-account proofs in chat.

## 4. Rebuild and compare the return

Prepare a side-by-side bridge:

| Item | Previously filed/processed | Corrected amount | Source/evidence | ITR-U effect |
|---|---:|---:|---|---|
| Income by head | | | | |
| Deductions and losses | | | | |
| Total income | | | | |
| Tax, surcharge/cess, relief | | | | |
| Interest/fee | | | | |
| TDS/TCS/advance/self-assessment tax/FTC | | | | |
| Additional tax for updated return | | | | |
| Net payable/refund and payment proof | | | | |

Use the exact AY's ITR-U form/utility. Recompute all affected schedules and downstream totals; do not patch only the omitted line. For foreign income, reconcile gross income, income head, FSI/TR and Form 67; for Schedule FA use its instructed reporting period and asset ledger. Verify no prohibited refund/loss/tax reduction is created.

## 5. Tax and timing

Calculate ordinary tax, interest, fee, additional tax and payment due using the current statute and AY-specific utility. Determine the applicable additional-tax band from the statutory filing window and actual filing date; do not hardcode prior-year percentages. Confirm payment credits post to the correct AY before submitting.

An updated return generally does not itself provide immunity under other tax laws. Separately analyze foreign-asset reporting/penalty exposure, disclosure schemes, assessment proceedings and notice-response deadlines; do not present ITR-U as a cure for every disclosure issue.

## 6. Independent verifier gate

The verifier must report:

- Eligibility conclusion and exact authority/version relied on.
- Window/deadline and any applicable statutory exclusion considered.
- A complete old-to-new income/tax/payment bridge.
- Proof that the result satisfies the updated-return tax-increase requirement and does not create an impermissible refund or loss outcome.
- Form 67/FTC timing and cross-schedule reconciliation where relevant.
- Outstanding notice, proceeding, payment or professional-judgment questions.

If a restriction cannot be ruled out from evidence, the result is `Not verified`; do not submit or label the ITR-U filing-ready.
