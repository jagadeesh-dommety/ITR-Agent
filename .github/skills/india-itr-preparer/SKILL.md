---
name: india-itr-preparer
description: "Prepare Indian individual income-tax returns end to end: request the right documents, choose the ITR form, reconcile income and deductions, prepare schedules and Form 67, and assemble a filing-ready draft packet. Use for ITR preparation, corrections, foreign income/assets, FTC, or notices."
---

# Indian individual ITR preparation

This skill is generic. It does not contain any taxpayer's personal case figures. Work for the specific AY and taxpayer facts; return forms, law, thresholds and deadlines change.

Before preparing, apply the generic lessons in `references/reusable-lessons.md`. If foreign equity, foreign assets, or FTC are involved, also read `references/form67-foreign-income.md` and `references/script-runbook.md`.

## 1. Intake: establish scope before calculations

Start with one concise, staged intake. First ask for these facts and the names/periods of documents already available; then request only the documents that match the reported income, transactions, filing route, or open issue. Do not ask the taxpayer to upload every category or an identity packet.

- FY/AY and whether this is an original, belated, revised, updated, or first return; earlier filing date/acknowledgement can be checked in a local document, but need not be pasted into chat.
- Residential status; age category; taxpayer type; jurisdiction and tax regime, if already chosen.
- Income sources: salary/pension, house property, business/profession, capital gains, interest/dividends/other sources, foreign income, agricultural income, and exempt income.
- Deductions, losses brought forward/set off, tax-saving investments, donations, and regime election.
- Indian and foreign TDS, advance tax, self-assessment tax, foreign tax, tax notices/intimations/demands, and prior returns.
- Foreign accounts/assets, signing authority, beneficial ownership, employer equity, foreign trusts, or income outside India.
- Any relevant transactions, such as property, securities, mutual funds, virtual digital assets, gifts, or share buybacks.

Then request only the documents relevant to the answers. See `references/document-request.md`. Do not request identity scans (PAN/Aadhaar), passwords, OTPs, login access, or bank-account proof in chat. Where a tax identifier or validated bank account is needed, the taxpayer enters it directly into the official utility/portal. Ask the user to provide redacted records or place necessary files in the agreed local workspace. Use only the minimum necessary evidence; never infer that absent documents mean zero income.

## 2. Source-first evidence and reconciliation

1. Create a private inventory by AY/FY, source, period, and whether received. Record file name and page/row for each figure.
   - If correcting multiple years, inventory the filed return, filed Form 67, processing intimation, AIS/TIS/26AS, and tax-payment proof for **each year being corrected**.
   - For carry-forward losses/credits, include the originating return and processed result plus relevant intervening returns.
   - For foreign assets/lot-based holdings, request prior-year opening holdings and acquisition/sale history far enough back to account for every asset held during each FA period under review.
2. Prefer original third-party documents and government records over summaries: Form 16/pay slips, bank/broker statements, AIS/TIS/26AS, contract notes, tax payment challans, prior ITR/acknowledgement, processed intimation, and official notice.
3. Reconcile each annual statement to payment/transaction-level evidence where available. Resolve duplicates, reversals, reinvested distributions, gross-vs-net amounts, and period boundaries.
4. Distinguish:
   - calendar-year data from financial-year data;
   - gross income from tax withheld and net proceeds;
   - acquisition/perquisite cost from sale proceeds;
   - income earned/received from amounts merely shown as account balances.
5. Maintain an exceptions list. For each unresolved item state the amount/range if known, affected schedule, what evidence would resolve it, and whether filing should be blocked.

### Optional script execution

Use `references/script-runbook.md` whenever a supported extraction or calculation script is relevant. Inventory the input files first, run only scripts whose required evidence is available, retain a private command/output log, and independently tie each material result to source documents. State clearly which tools ran and which calculations remain manual. Never present a script result as a complete return, a legal conclusion, or a filed submission.

## 3. Select the correct ITR and filing route

Use the official form applicability rules for the exact AY and taxpayer facts. Check eligibility for the chosen form; don't assume ITR-1/ITR-4 can be used when foreign income/assets, capital gains, business income, or other excluded conditions apply. Select the applicable form (ITR-1/2/3/4 or other form) only after checking current instructions.

Determine the filing route separately:

- Original/belated return, revised return, updated return (ITR-U), or a response/rectification after processing.
- Whether the statutory window remains open and whether the selected route is available given notices, assessments, losses, or tax effects.
- Applicable return section/code, required original return details, additional tax, interest, and e-verification deadline.

Verify every deadline and restriction against current official sources for that AY. Never reuse a previous year's date without checking.

If considering an updated return (ITR-U), read `references/updated-return-itr-u.md` before recommending or preparing it. For the complete Form 67-to-ITR-U sequence, file artifacts, CSV templates and validation gates, also read `references/form67-itr-u-end-to-end-runbook.md`.

## 4. Prepare only applicable schedules

Create a schedule applicability matrix before populating the form. Common individual-return schedules include:

| Area | Source reconciliation / checks |
|---|---|
| General / Part A | PAN and personal particulars from source only; status, filing section, bank validation, audit or representative details where relevant |
| Salary | Form 16 parts, payslips, perquisites, exemptions and salary components; reconcile gross salary and TDS |
| House property | Ownership, rent, municipal tax, interest certificate, co-owner share, loss/set-off limits |
| Business/profession | Books/statements, turnover, expenses, presumptive eligibility, audit applicability, brought-forward losses |
| Capital gains | Broker/custodian transaction ledger, acquisition cost, corporate actions, holding period, exemptions, withholding; reconcile to AIS |
| Other sources | Bank interest, dividends, family pension, prizes and other taxable receipts; gross up withholding where needed |
| Deductions / losses | Evidence, eligibility, regime restrictions, limits, carry-forward and set-off rules for the AY |
| TDS / TCS / tax payments | Match Form 26AS/AIS and certificates; challan BSR/date/serial/amount; avoid duplicate credit |
| FSI / TR / Form 67 | If foreign-source income and FTC apply, country/source/head, foreign tax, Indian tax attributable, treaty relief and matching form |
| FA / AL | If applicable, use exact prescribed period, asset ownership/beneficial-interest, peak/closing values, income and proceeds; don't omit assets sold during the period |
| Part B-TI / TTI | Reconcile total income, tax, rebate, surcharge/cess, interest, fee, credits and balance payable/refund with schedules |

Use the current AY's notified form labels and utility, not memory of an older schema. If a form field or schedule differs by year, record the exact version and source.

### Foreign income, assets, and Form 67

Read `references/form67-foreign-income.md` whenever foreign income, assets, or FTC are involved.

Key control: Schedule FA may use a calendar-year reporting period, while income and FTC schedules generally use the relevant financial year. Confirm the exact period in the AY-specific instructions. Do not force them to match.

Report foreign income under the correct head and gross amount. Form 67 is a supporting FTC statement, not an income-reporting return; its AY and amounts must agree with the ITR's foreign-income and relief schedules. Confirm whether Form 67 is required, the current deadline, attachment/evidence rules, treaty article/rate, and exchange-rate method from the law and instructions applicable to the AY.

For foreign custodial accounts and equity lots, use source confirmations for historical lot dates/values and distinguish account cash from securities. Do not duplicate a broker account in a separate bank-account table; bridge account-level A2 to security-level A3 with documented cash and timing differences. Verify any separate Form 67 filing through its portal receipt, not from the ITR JSON.

### Tax, interest, and payment

Calculate total income and tax under the selected regime; apply loss set-off, deductions, rebate, surcharge, cess, relief, TDS/TCS, advance tax, and foreign tax credit in the legally prescribed sequence. Calculate each applicable interest/fee independently and explain its basis. Do not round individual inputs inconsistently; follow the utility/form's rounding instructions and document the chosen method. Compare expected refund or balance with actual challans and portal credit.

## 5. Required output: filing-ready packet

Do not return an unstructured narrative as the only deliverable. Assemble:

1. **Filing cover sheet:** AY/FY, taxpayer facts relevant to form selection, chosen ITR, filing route, regime, and verified deadline.
2. **Document/evidence index:** document, period, relevant values/pages, received/missing status; keep identifiers out of summaries.
3. **Income and deduction computation:** source-to-head bridge, gross/net and tax withheld, exclusions, loss treatment, and total income.
4. **Schedule entry workbook:** every applicable form schedule/field, value, source reference, formula, and reconciliation. Use `Not applicable` only when supported; don't leave an unexplained blank.
5. **Foreign tax credit packet when applicable:** Form 67 draft/checklist, payment-by-payment tax conversion, foreign income-to-OS/FSI tie-out, treaty basis, withholding evidence and Indian tax attributable.
6. **Tax payable/refund bridge:** tax, surcharge/cess, relief, TDS/TCS, advance/self-assessment tax, interest/fee and resulting balance, each tied to source.
7. **Final ITR shape:** populated return using the selected AY's official utility, with all applicable schedules; cross-schedule totals equal Part B-TI/TTI and tax-payment schedules. Provide a structured field-entry sheet if the actual utility cannot be used. Do not hand-author or edit portal JSON as a substitute for the official utility.
8. **Issues & decisions log:** open questions, assumptions, risk, and person who must decide.
9. **Independent verifier report** using `india-itr-verifier`, followed by a final taxpayer approval checklist.

Never call a return filed until it is submitted and verified by evidence (acknowledgement/e-verification status). Never transmit, pay, or respond to a notice without explicit user approval.

## 6. Source and privacy standards

- Use the hierarchy: applicable statute/rules and notifications → current AY return form and official instructions/utility → official circulars/FAQs → professional guidance. Cite source name, provision/question, year/version, and page/URL for material tax conclusions.
- If sources conflict or a fact is not evidenced, disclose the conflict and stop short of a definitive conclusion. Recommend a CA/tax lawyer for material legal judgment or exposure.
- Do not upload tax records to third-party services unless the user explicitly authorizes that specific transfer. Prefer local extraction and public market/reference data only.
- Do not put PAN, Aadhaar, bank/broker account numbers, login data, OTPs, acknowledgement numbers or DIN in generic deliverables. Keep evidence paths private. Restrict generated file permissions and remove temporary extracts.
- Never store personal tax figures in a generic skill, agent, or reusable template.

## References

- `references/document-request.md` — targeted document intake checklist.
- `references/schedule-map.md` — generic schedule and final output crosswalk.
- `references/form67-foreign-income.md` — foreign income, FA period, FTC and Form 67 controls.
- `references/script-runbook.md` — applicable helper scripts, exact input formats, execution and limitations.
- `references/reusable-lessons.md` — generic lessons distilled from earlier ITR review work.
- `references/updated-return-itr-u.md` — ITR-U eligibility, restrictions, evidence and independent checks.
- `references/form67-itr-u-end-to-end-runbook.md` — end-to-end Form 67/ITR-U operations, workpapers and validation.
