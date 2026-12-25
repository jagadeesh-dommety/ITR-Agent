# Form 67 and ITR-U: end-to-end work runbook

This is a generic preparation and verification procedure for an Indian individual return involving foreign income/foreign tax credit (FTC), a possible updated return (ITR-U), or both. It is not a conclusion that a particular taxpayer is eligible for FTC or ITR-U. The exact Act, Rules, treaty, return form, Form 67, ITR-U, portal workflow, deadlines, utility and schema must be verified for the taxpayer and assessment year (AY).

**Privacy rule:** this is a public template. Never add a taxpayer's PAN, Aadhaar, foreign tax number, bank/broker account number, acknowledgement number, DIN, personal figures, original document, return JSON or populated workpaper to this folder or its Git history. Copy blank templates into a separate private case workspace before filling them.

## 1. What this runbook covers

Use the Form 67 workflow when a return claims credit for eligible foreign tax on income that is also taxable in India. Use the ITR-U workflow only after separately checking whether section 139(8A), section 140B, the current ITR-U form and the utility permit the specific correction.

Keep these functions distinct:

| Item | Purpose | Does not do |
|---|---|---|
| Income schedule (for example, Other Sources for a dividend when that is the correct head) | Reports gross income under Indian tax law | Does not claim FTC by itself |
| Schedule FSI | Summarizes foreign-source income by source/country and head as the current form requires | Does not replace the income schedule |
| Schedule TR | Summarizes relief claimed under the applicable treaty/domestic provision as the current form requires | Does not prove foreign tax was paid |
| Form 67 | Supports a foreign tax credit claim, subject to current law and evidence | Does not report omitted income or foreign assets and does not guarantee credit |
| Schedule FA | Reports foreign assets/accounts for the prescribed period when applicable | Does not replace income reporting or an FTC claim |
| ITR-U | Updates an eligible return under the current statutory route | Is not a general correction, appeal, rectification, notice response, or cure for every foreign-asset issue |

### Stop before filing if

- The AY, FY, residency, affected return version, notice/proceeding status or filing deadline is unknown.
- Source statements do not establish gross income, tax paid/withheld, currency, dates or foreign jurisdiction.
- Form 67 timing, tax-credit eligibility, ITR-U bar/window, or a foreign-asset consequence is unresolved.
- A tax credit, tax payment or return figure is based only on a broker summary, a script output, an unsupported assumption or an unverified prior-year figure.
- The proposed updated return might be barred, reduce tax/increase a refund, create/increase a loss, or change carry-forwards in a way not permitted by current law.

Mark the case `Not verified` and list the missing evidence or legal question. Do not turn a blank into zero or a conclusion into a default.

## 2. Establish the case and secure the work area

### 2.1 Write a private scope sheet

For each correction, record locally:

- FY and corresponding AY; taxpayer type and residential status for that year.
- Income source, country, currency, Indian income head and whether the income was included in a filed return.
- Return history for that AY: original/belated/revised/updated versions, filing dates, processing status and any notice/order.
- Intended action: prepare Form 67, prepare a return, consider ITR-U, answer a notice, or refer for professional advice.
- A list of open facts and the decision-maker for each.

Do not put PAN, foreign TIN, account numbers or acknowledgement/DIN values in chat, public issue trackers, sample CSVs or this repo. The taxpayer enters identifiers only where the official portal or utility requires them.

### 2.2 Keep case data out of the public kit

Use a private directory outside the Git checkout. Example layout (replace only the neutral case label; do not use a PAN or account number in the path):

```text
private-case/
  intake/
  source-documents/
  prior-returns-read-only/
  workpapers/
  official-utility/
  filed-proofs/
  logs/
```

Set restrictive permissions on the directory and generated files. Keep originals unchanged; work on authorized copies. Do not upload tax records to an external service. Do not commit populated CSVs, ITR JSON, PDFs, screenshots, portal downloads, logs or output files.

### 2.3 Build the evidence inventory first

Copy `templates/document-index.csv` and `templates/filing-history.csv` into the private case directory. Give each source a neutral `document_id` and cite that ID plus page/row in every workpaper. Store the real filename/path only in the private inventory.

Collect only what is relevant:

**Foreign-income / FTC evidence**

- Dividend, interest, salary, equity-compensation or other foreign-income statements at transaction/payment level where available.
- Foreign tax certificate/withholding statement and evidence of the tax actually paid or withheld; identify refundable, reversed, disputed or subsequently refunded amounts.
- Broker, employer, payer or bank detail that identifies payment date, gross amount, currency, source country and tax.
- Prior-year Form 67, its filing evidence, and the ITR in which its credit was claimed, if applicable.
- Treaty text/protocol or domestic-law source used for the claim, plus the official AY instructions.
- Exchange-rate evidence required by the applicable rule for each income/tax event.

**ITR-U / return-correction evidence**

- Every filed return and computation for the AY in scope, plus the official acknowledgement and processed intimation for each version.
- The prefill/AIS/TIS/26AS and tax-credit/challan data used for the return.
- Form 67 and its filing proof if FTC is claimed.
- Source evidence for every changed income, deduction, loss, credit, asset or payment.
- Complete notice/order/proceeding and response history where relevant. Keep deadlines in the private case file.
- Prior-year/intervening returns and processed results if a loss, credit or carry-forward is affected.

**Foreign-asset evidence, when relevant**

- The exact Schedule FA period from that AY's instructions.
- Broker/custodian statements, account cash balances, all still-held historical lots, original acquisition/vest/purchase evidence, disposals, dividends and proceeds.
- Year-end evidence for pending/unsettled purchases and contributions. Distinguish a transaction/acquisition date from a later broker posting date and document the current-AY treatment.
- Records needed to bridge whole custodial-account values (A2, including cash/other assets) to underlying security/lot values (A3). Do not force equality or duplicate one custodial broker account as a separate bank account; classify accounts using the exact current-AY tables.
- Prior FA schedules and the source records needed to establish opening/peak/closing values and continuity.

Do not request identity scans, credentials, OTPs, full account proofs or unrelated documents in chat. Ask for a specific missing statement/period instead of an unfiltered upload.

## 3. AY-specific legal and form preflight

Complete `templates/itr-u-eligibility.csv` before computing an ITR-U. Complete the `current_source`, `source_version_or_date` and `source_reference` columns with actual authority, not a generic citation.

For the relevant AY and filing date, retrieve and save locally the current:

1. Income-tax Act provisions on double-tax relief (sections 90, 90A and/or 91 as relevant), updated returns (section 139(8A)), tax/payment computation for an updated return (section 140B), and any connected provisions.
2. Income-tax Rules provisions for FTC (including Rule 128 as currently amended), Form 67, the ITR-U form/rules and any applicable payment/filing requirements.
3. Notified ITR form, ITR-U, instructions, schema and official utility for that AY and return category.
4. Official e-filing Form 67/ITR-U guidance and portal workflow for the same AY.
5. Applicable DTAA, protocol and source-country tax evidence for each foreign tax claim.

Record source title, provision/paragraph, version or publication date, retrieval date, and URL/local document reference. If the official portal help text appears inconsistent with the current Act/Rules or a later notification, stop and resolve the conflict; do not silently choose the convenient reading.

The official portal help page for the applicable AY may describe Form 67 as due by the section 139(1) return due date. Treat that as a prompt to verify the current Rule 128 text and any applicable amendment/exception for the actual return route—not as permission to use a prior-year deadline or assume a late form is accepted. Record the exact conclusion before claiming FTC.

## 4. Form 67: payment-to-claim workflow

### Step 1 — Decide whether there is an FTC claim

For each item of foreign tax, establish:

- Foreign income that is included in the Indian return and its correct Indian head.
- Country/source that imposed the tax; do not assume the broker's location is the source country.
- Whether a treaty route (section 90/90A) or unilateral relief route (section 91) applies.
- Whether the foreign tax is eligible under the current Rule 128 and is actually paid/withheld and evidenced.
- Whether the amount is disputed, refundable, reversed, later refunded or otherwise not finally borne; document the current rule's treatment.
- The current Form 67 deadline, filing sequence and supporting-document requirements for the return route.

Foreign withholding is not a reduction of gross income. Do not claim every amount labelled “tax” on a broker statement as credit: separate tax from fees, estimated withholding, refundable withholding, transaction levies and amounts not borne by the taxpayer.

### Step 2 — Build one row per payment or tax event

Copy `templates/foreign-payment-ledger.csv` into the private work area. Use a separate row for each dividend/other income payment and its associated foreign-tax event. Link each row to a source document ID and page/transaction reference.

For every row:

1. Enter payment date and FY; determine AY from the actual return year, not from the statement's calendar-year label.
2. Enter country/source, payer, income nature and Indian income head. Mark uncertain source/head as `question`, not an assumption.
3. Enter gross income in the original currency before foreign tax. Record foreign tax separately in its original currency and identify whether paid, withheld, disputed, refunded or unknown.
4. Reconcile duplicate evidence (for example, a broker activity row and an annual tax certificate) so one tax amount is not counted twice.
5. Reconcile annual broker certificates to the payment dates in the Indian FY. Do not assign a calendar-year statement total wholesale to an April–March return period.
6. Link all unsupported, missing or conflicting rows to an exception in `templates/decision-log.csv`.

For foreign dividends, include the pay dates falling in the Indian FY for OS/FSI/Form 67 purposes. If Schedule FA applies, build a distinct ledger for its instructed reporting period; do not reuse the income-period total as the FA total.

### Step 3 — Record exchange-rate evidence separately

Use `templates/fx-rate-evidence.csv`. Confirm the statutory conversion rule independently for:

- Income amount and the relevant receipt/credit date.
- Foreign tax amount and its payment/withholding date.
- Any asset valuation, proceeds or other event with a distinct conversion rule.

For each conversion save currency, rule, rate date, rate, source, source file and unrounded result. Apply the rate required by the current law; do not select a convenient transaction-date, month-end or broker rate without authority. Do not use the Form 67 calculator for a different currency, income type or rule than its documented scope.

If using the bundled `scripts/form67_calc.py`, it is only a first-pass workpaper for USD dividend rows with the documented date/rate assumption. Its input headers are exactly:

```csv
pay_date,broker,gross_usd,tax_usd,evidence
```

The rate file must have the columns expected by `scripts/common.py` (`DATE` and `TT BUY`). The helper:

- filters payment rows to the supplied FY start;
- applies its coded prior-month-end rate lookup;
- prints row-rounded and aggregate-rounded totals; and
- does not determine legal eligibility, treaty relief, Indian tax attributable, or the correct credit for other income/currencies.

Use it only after confirming its rule/date assumptions match the actual AY and tax event. Save output privately, verify every row against the source, choose one rounding method consistent with the official utility, and record any difference. A successful script run is not proof of correct law or a filed Form 67.

### Step 4 — Reconcile gross income before computing credit

Copy `templates/form67-reconciliation.csv`. Reconcile, by country/source/head and payment:

1. Source-document gross amount in foreign currency.
2. Converted gross amount under the applicable rule.
3. Amount included in the Indian income schedule for the correct FY/AY.
4. Country/head amount carried to FSI.
5. Corresponding relief/tax data in TR.
6. Amount and foreign tax presented in Form 67.

The gross income in the head schedule, FSI and Form 67 must be explainable from the same payment ledger. FSI/TR are not a second income inclusion. If amounts differ because the form aggregates by country/source or rounding, show a row-level bridge and explain the difference.

### Step 5 — Compute provisional eligible foreign tax and Indian limit

For each claim, calculate separately:

- Foreign tax actually paid/withheld and supported, converted under the applicable rule.
- Tax that is potentially creditable after current Rule 128 conditions, treaty/domestic-law limits, disputes/refunds and source-country treatment.
- Indian tax attributable to the relevant foreign income, computed using the current AY method and the taxpayer's actual return.
- Provisional credit claim, limited as required by the current law and Form 67/utility.

Do not use the gross foreign withholding as the credit automatically. Document the formula, rate, source, rounding and excluded amounts. Treat unresolved attribution/eligibility as a blocker for the claim and refer material treaty or legal judgments to a qualified CA/tax professional.

### Step 6 — Map the workpaper to the live Form 67

Use the latest Form 67 and its online form/utility for the correct AY. Do not copy field numbers or names from an old screenshot, sample JSON or a different AY. Map each corresponding live field as follows:

| Current form field purpose | Enter from | Check before moving on |
|---|---|---|
| Taxpayer and AY particulars | Official portal profile and the return being corrected/prepared | AY is the same AY in which the related income is included; enter identifiers only in the official portal |
| Country/territory and foreign taxpayer identifier, if requested | Foreign tax certificate/official source record | Use the jurisdiction that imposed the tax; do not invent a TIN or use the broker's country without support |
| Nature/source of foreign income | Payment ledger and source statement | Matches the actual income type and Indian head; split distinct sources if the form requires |
| Gross income outside India | Gross source amount and its verified conversion | Before foreign tax withholding; not net cash received |
| Income offered/assessed in India, if requested | Correct Indian schedule and income bridge | Agrees to the return's head and FSI for this AY |
| Foreign tax paid/withheld | Tax certificate/transaction proof and FX workpaper | Only tax supported as paid/borne and eligible under current law |
| Foreign tax amount in INR / exchange details, if requested | Rate-evidence ledger | Rule, date, rate and rounding are documented; no copied rate from an unrelated payment |
| Treaty/domestic-relief basis and rate/article, if requested | Applicable DTAA/protocol or Act and tax workpaper | Article and source-country treatment are actually applicable; do not default to a remembered article/rate |
| Credit/relief amount claimed | FTC calculation and Indian tax-attributable limit | Does not exceed the current statutory/treaty limit; agrees with TR and the ITR |
| Dispute/refund declarations, if requested | Tax-status evidence | Truthfully disclose and apply current consequences; investigate later refund/reversal |
| Attachments/supporting documents | Current portal requirement and evidence index | Attach readable, relevant support; retain original records privately |
| Verification/declaration | Authorized taxpayer/representative | Review declaration and submit only with approval |

Some form versions aggregate lines differently or omit a workpaper field. The live form controls: do not force a one-to-one mapping where its instructions prescribe aggregation. Keep the payment-level bridge as support.

### Step 7 — Validate and file Form 67

Before pressing submit, check:

- Correct AY and taxpayer profile.
- Form 67 filing time and order under the currently applicable Rule 128 and portal instructions, including the actual return route.
- Country, income type/head, gross-vs-net treatment, tax payment evidence and conversion for every row.
- Treaty/domestic basis, eligibility, disputed/refunded tax treatment and Indian tax-attributable cap.
- Form 67 amount ties to the income schedule, FSI and TR; no duplicate foreign tax.
- Attachments are complete, readable and for the same claimant/period; no unrelated records.
- One rounding convention is used throughout and all variance is explained.

Prepare and reconcile Form 67 before finalizing the return so its values can be checked against the schedules. Submit it in the order and by the deadline required by the current Rule 128 and portal workflow; if the applicable rule requires it before the return, submit it first. Do not assume a later filing cures an untimely claim. Submit only after the taxpayer approves. Save the filed Form 67, submission timestamp, acknowledgement/transaction proof and attachments list under the private case folder. Re-open/download the filed form if available and compare its stored values to the workpaper. A draft or browser “success” screen without submission evidence is not a filed form.

## 5. ITR-U: eligibility, rebuild, tax and filing

### Step 1 — Identify the correct remedy before selecting ITR-U

Compare routes under the actual facts and current law:

| Situation | Route to investigate first |
|---|---|
| Original/belated return not yet filed | Current section 139 filing windows and form eligibility |
| Error while statutory revised-return window remains open | Revised return under current section 139(5) rules |
| Apparent mistake in a processed intimation | Rectification eligibility and deadline |
| Assessment/order/notice/appeal already exists | Exact response/appeal/rectification route and deadline |
| Correction increases tax or reduces a refund, and other legal tests may be met | ITR-U eligibility under sections 139(8A)/140B and current ITR-U instructions |
| Correction only changes foreign-asset disclosure or does not create the required tax effect | Do not assume ITR-U is available or cures the asset disclosure; obtain AY-specific legal advice |

Do not choose ITR-U merely because a return was processed or a portal option appears. A demand response, revised return, rectification, appeal or professional advice may be required instead.

### Step 2 — Complete the statutory eligibility gate

Use `templates/itr-u-eligibility.csv` and record a sourced yes/no/unknown for every current legal test:

1. Exact AY, end of AY, intended filing date and current statutory time window.
2. Whether the taxpayer/return is within the current section 139(8A) conditions.
3. The required tax effect under current law: whether the updated return creates the required additional tax liability or reduces a refund, and whether it would instead reduce tax or increase a refund.
4. Whether it reports/increases a loss, affects a carry-forward or changes another amount prohibited by the current provision.
5. Whether search, requisition, survey, assessment/reassessment/recomputation/revision, prosecution, notice, specified information or another statutory restriction applies.
6. Any previous ITR-U or other filing that affects the route.
7. Whether the specific proposed schedule change is supported by the current ITR-U form/utility.
8. Whether the change is solely a foreign asset disclosure, has a related untaxed-income correction, or raises separate Black Money Act/other exposure.
9. Whether the current ITR-U tax/payment condition can be satisfied by the actual filing date.

This checklist is not exhaustive and does not decide the legal result. Read the exact current Act/Rules, amendments, current utility validation and official instructions. A `No` or `Unknown` on a required condition is a blocker until resolved. If facts involve a proceeding, bar, close deadline, foreign assets or material penalty exposure, obtain CA/tax-lawyer review before filing.

### Step 3 — Reconstruct the prior return actually filed/processed

Use a separate row in `templates/filing-history.csv` for each return version. Obtain the actual filed return and processed result; do not rely on a draft, memory, or a tax-software summary.

- Keep the original JSON/downloaded return read-only and private.
- Run `scripts/extract_itr_json.py` only for supported ITR-1/ITR-2 JSON. Its output omits selected identifiers but includes tax/financial figures; keep it private. It is not a general JSON validator and its schema/section legend must be checked against that AY.
- Reconcile the filed figures to the acknowledgement, computation, AIS/TIS/26AS, challans and CPC intimation.
- Separate what was filed from what the CPC processed. A processing adjustment may change the correct comparison base.
- If an ITR-U was filed previously, retrieve that filed version and the current law to determine the effect on eligibility.

Do not hand-edit any original/processed JSON. Do not construct an ITR-U JSON by copying a prior-year schema.

### Step 4 — Build a complete old-to-new bridge

Copy `templates/itr-u-old-new-bridge.csv`. Use one row per affected current-utility schedule/field and include unchanged lines needed to prove totals. For every row record:

- Filed amount and, separately where relevant, processed amount.
- Corrected amount supported by source evidence.
- Difference, sign and explanation.
- Source document IDs/page/row and calculation/workpaper reference.
- Current utility field/schedule label and ITR-U reason category actually offered.
- Effect on gross income, total income, tax, refund, loss, credit/carry-forward, foreign asset disclosure and other schedules.

Recompute the entire return affected by the change—not just the omitted amount. Revisit income heads, deductions/regime, loss set-off, TDS/TCS, advance/self-assessment tax, interest/fee, foreign relief, tax payments and total liability. Do not silently overwrite the prior number.

### Step 5 — Rebuild foreign income and FTC for the corrected AY

If the ITR-U adds foreign income:

1. Add the supported gross income to the correct Indian head for the FY/AY.
2. Rebuild FSI and TR using the exact current ITR utility and applicable country/source/head.
3. Confirm Form 67 is for the same AY and satisfies current Rule 128 timing/evidence requirements. A Form 67 from another AY is not a substitute.
4. Recompute the allowable foreign tax credit and Indian tax attributable under current law; do not carry the full foreign withholding across automatically.
5. Reconcile the resulting tax credit to the ITR-U tax/payment computation. The Form 67 amount, FSI, TR and income schedule must tie or have an explained, documented aggregation/rounding difference.
6. If the ITR-U utility does not support a required schedule/change, or the legal treatment is unclear, stop and ask a qualified professional. Do not edit the utility's JSON to force acceptance.

If a foreign asset was omitted, separately determine whether and how the current return form permits correcting the relevant Schedule FA period. ITR-U does not automatically settle Black Money Act reporting/penalty exposure or make an asset-disclosure route available. Analyze the income correction and asset correction as separate legal questions.

### Step 6 — Compute updated-return tax and payment

Copy `templates/itr-u-tax-bridge.csv`. Use the current AY official ITR-U utility/computation and the current section 140B rules to determine:

- Updated total income and ordinary tax under the correct regime.
- Surcharge, cess, rebate, relief and FTC as applicable.
- Interest/fee and other amounts required under the current provisions.
- Tax/credits/payments already available and amounts paid for this AY.
- Additional tax for the updated-return filing period as at the intended filing date.
- Net amount payable or refund outcome and proof that the statutory ITR-U tax-effect condition is met.

Do not hardcode a prior-year additional-tax percentage, filing window, interest rate, due date or challan mapping. The statutory period/rate can change and depends on the date and return facts. Recalculate if the intended submission date changes. Never use a refund-shaped “success” fallback if the official computation shows an amount due or a restriction.

Before filing, verify the applicable payment timing, tax type/minor head, AY, challan status and portal credit rules. If payment must precede submission, wait for the payment to appear/validate as current instructions require. Keep challan proof and match its amount/date/AY to the updated return.

### Step 7 — Prepare the current official ITR-U return

In the official e-filing portal or AY-specific offline utility:

1. Select the correct AY and current ITR form based on eligibility and all income sources.
2. Select the updated-return route only after the eligibility gate is approved.
3. Enter/update the filing-status and prior-return details exactly as requested by the current form, using the filed return and acknowledgement privately.
4. Select the current ITR-U reason/category that accurately describes the correction. Do not select a convenient category that does not match the evidence.
5. Enter the complete corrected income and every dependent schedule. Do not enter only the incremental income if the utility expects a complete updated return.
6. Re-enter/verify deductions, losses, TDS/TCS, tax payments, foreign income/FTC and all other schedule totals as the current utility requires.
7. Complete the current ITR-U additional-tax and payment fields using the official computation. Do not reuse the old ITR's Part B-TI/TTI.
8. Run the utility's validation. Resolve all hard errors and explain every warning. Do not suppress a warning by entering a false zero/N/A.
9. Save the official utility's output/JSON as a generated artifact, read-only after export. Check the version/schema and preserve the exact file uploaded.
10. Have the independent verifier review the evidence, matrices, bridge, Form 67, utility output and payment proof. Obtain taxpayer approval before submission.

Map the current ITR-U and return fields to evidence before entry:

| Current form field purpose | Enter from | Check before moving on |
|---|---|---|
| AY, taxpayer/status, selected ITR form | Official return history and current form eligibility | AY and form are correct for the taxpayer and all income sources |
| Updated-return filing status and prior-return details | Actual filed return and acknowledgement | Use the correct original/revised/updated history and filing section; do not copy a draft |
| ITR-U reason/category | Documented error/omission and current ITR-U options | The selected category describes the facts; do not choose by convenience |
| Income and schedules | Source documents and completed old-to-new bridge | Enter the complete corrected return values required by the utility, not only the delta |
| Foreign income, FSI/TR and FTC | Payment ledger, Form 67 reconciliation and official Form 67 proof | Correct AY/head/country, gross amount, eligible tax and cross-schedule totals |
| Deductions, losses and carry-forwards | Current evidence and prior filed/processed schedules | Recalculate current restrictions; no unsupported loss/credit carry-forward |
| Tax, relief, interest/fee and additional tax | Current AY utility and sections 139(8A)/140B computation | Reconcile every line and use the actual intended filing date |
| Tax payments/credits | Challans, TDS/TCS records and portal credit | Correct AY and tax head; no payment counted twice or credited from a bank debit alone |
| Bank/account or verification information, if required | Taxpayer's official portal profile | Enter only in the official portal; never place full account details in workpapers or chat |
| Declarations, eligibility answers and verification | Evidence, current instructions and taxpayer approval | Every answer is true and supported; unresolved legal eligibility blocks submission |

The names/order of ITR-U fields, reason categories and JSON schema are versioned. The current notified form, instructions and utility control; this runbook intentionally does not publish a stale JSON skeleton.

### Step 8 — Submit, verify and close

After explicit approval:

- Submit the ITR-U through the authorized current portal/utility workflow.
- Save the filed return, submission timestamp, acknowledgement, ITR-U computation, payment/challan proof and e-verification status in the private case folder.
- Confirm the filed AY, form, updated-return section, amount payable/paid, Form 67/FTC, and schedule totals using the submitted copy—not the local draft.
- Complete e-verification within the currently applicable time limit and retain proof.
- Later compare the CPC intimation to the filed computation; record any mismatch and its deadline/route for response.
- Update the issue log to `filed` only when portal evidence supports it. A generated JSON, upload attempt, payment instruction or draft is not proof of filing.

## 6. CSV/JSON artifacts: what to create and when

All CSV templates below are blank, public schemas. Copy them outside Git before use. Dates use ISO `YYYY-MM-DD`; numeric amounts use decimal points and no currency symbols; currency is an explicit column. Keep one row per payment, tax event, return version or validation. Blank means missing/not yet researched; use an explicit value such as `0` only when source evidence proves zero. Do not store taxpayer identifiers in any template.

| File/template | Create/update at | Purpose and key checks |
|---|---|---|
| `templates/document-index.csv` | Intake | Tracks source period, location and evidence references; identifiers stay in the private local file |
| `templates/filing-history.csv` | Intake and return reconstruction | One row per filed return/version; reconcile to submitted copy and CPC processing |
| `templates/foreign-payment-ledger.csv` | After source inventory | Payment-level gross income/tax event ledger; tie to source pages and FY/AY |
| `templates/fx-rate-evidence.csv` | During conversions | Separate rate evidence for income, foreign tax and other event types |
| `templates/form67-reconciliation.csv` | Before Form 67 and again before ITR submission | Country/source/head reconciliation of gross income, tax, provisional credit, FSI/TR and Indian tax limit |
| `templates/itr-u-eligibility.csv` | Before tax recomputation | Sourced decision gate for each current legal restriction/window |
| `templates/itr-u-old-new-bridge.csv` | Before building ITR-U | Complete old/processed/new schedule and field bridge |
| `templates/itr-u-tax-bridge.csv` | After corrected return computation | Tax, payment, additional-tax and final-balance bridge |
| `templates/schedule-validation.csv` | Before verifier handoff | Applicability/status/source/utility amount for every current return schedule |
| `templates/validation-log.csv` | At each gate, through final review | Pass/fail/blocker record, source and correction/retest evidence |
| `templates/decision-log.csv` | As soon as a fact, legal issue or source conflicts | Assigns an owner and records impact, evidence needed and closure proof |
| `templates/form67-usd-dividends-script-input.csv` | Only if the bundled USD dividend script is applicable | Exact limited input schema for `form67_calc.py`; it is not Form 67 itself |

### CSV data dictionary

Use the following meanings consistently. Do not change headers for the bundled script input. For other templates, add a separate column only in the private workpaper and document it; do not silently repurpose an existing column.

| Template | Column groups and meaning |
|---|---|
| `document-index.csv` | `document_id` is a neutral key; `financial_year`/`assessment_year` and period dates identify coverage; `document_type`/`issuer` describe the source; `local_path` is private-only; `source_location` is page/row/transaction; `received_status` is `received`, `missing` or `not_applicable`; `used_for_schedules` lists applicable return areas; `notes` records a gap, not an identifier. |
| `filing-history.csv` | One row per filed version. `return_version` distinguishes original, belated, revised, updated or other route; `form_type`, `filing_section` and `filing_date` come from the filed return/acknowledgement; `processed_status` and `notice_or_proceeding_status` come from official portal records; `local_source_ref` points to a private document ID, not an acknowledgement number. |
| `foreign-payment-ledger.csv` | One row per payment/tax event. `payment_id` joins the rate and Form 67 workpapers; `source_document_id`/`source_location` prove the row; dates and FY/AY establish the periods; country, payer/source, income nature and Indian head establish classification; currency and foreign gross/tax preserve source amounts; status columns disclose paid/withheld, refund/dispute or uncertainty; income/tax FX columns independently record rule, rate date, rate and source; INR columns are computed outputs, not source values; `review_status` is `pending`, `pass`, `question` or `fail`. |
| `fx-rate-evidence.csv` | `amount_type` distinguishes income, foreign tax, asset value, sale proceeds or another event; `conversion_rule` names the applicable rule; `rate_date`, `rate`, `rate_source` and `source_document_ref` preserve evidence; unrounded and rounded INR amounts show the arithmetic and chosen rounding; `review_status` records independent checking. Use one row per payment and amount type when rules/dates differ. |
| `form67-reconciliation.csv` | One row per Form 67 claim grouping as the current form requires. `assessment_year`/`financial_year`, country, source and Indian head establish the claim; gross income/tax columns retain both source currency and INR; `eligible_foreign_tax_inr` is after the current-law review; `indian_tax_attributable_inr` supports the Indian limit; `provisional_credit_inr` is not final until verified; relief/article fields cite the legal basis; `form67_row_ref`, `fsi_row_ref` and `tr_row_ref` link the schedules; `source_document_refs`, status and notes document evidence and exceptions. |
| `itr-u-eligibility.csv` | One row per statutory test. `test_id` is a stable local key; `current_source`, version/date and reference point to the current authority; result is `yes`, `no` or `unknown`; evidence refs support it; conclusion explains application to facts; reviewer/date and blocker/action record the gate. Unknown on a required condition blocks filing. |
| `itr-u-old-new-bridge.csv` | One row per affected current utility field. Preserve previously filed and processed values separately; `updated_return_value` is the proposed complete corrected value; `change_from_filed` shows the arithmetic direction; `source_document_refs` and `calculation_ref` support it; `current_itr_u_reason` matches the reason category actually offered; impact column flags tax/refund/loss/credit effects; status and notes track review. |
| `itr-u-tax-bridge.csv` | One row per tax/payment item in the official computation. Compare prior and updated values, calculate the change, cite authority/formula and current utility field, identify payment proof and portal-credit status, then record reviewer status. Reconcile all rows to the utility's final payable/refund. |
| `schedule-validation.csv` | One row per section/schedule in the selected AY utility, including schedules marked not applicable. Record form version, applicability, status, source/workpaper refs, workpaper value, official utility value, difference, reason for N/A, reviewer/date and unresolved item. |
| `validation-log.csv` | One row per test at each gate. Identify stage/check, expected rule, source/method, inputs, result (`pass`, `fail`, `question`, `not_applicable`), reviewer/date, whether it blocks, corrective action and retest result. |
| `decision-log.csv` | One row per unresolved fact, source conflict, legal interpretation or route decision. State affected AY/schedule, evidence refs, impact, authority/evidence needed, decision owner, due date, status and the evidence that closes it. Do not put identifiers or sensitive facts in a shared copy. |
| `form67-usd-dividends-script-input.csv` | The bundled script requires `pay_date`, `broker`, `gross_usd`, `tax_usd`; `evidence` is an optional local reference. It accepts only the documented USD dividend calculation shape. Do not add columns and assume the script will use them. |

### JSON rules

- Preserve the source ITR JSON/downloaded return unchanged and private. Record its local document ID and hash if chain-of-custody matters.
- `extract_itr_json.py` is a read-only summary helper for supported ITR-1/ITR-2 shapes. It is not a JSON schema validator, does not support every AY/form, and prints private tax amounts.
- Use only the exact AY utility/schema to create the updated return. Never hand-author, edit, or “repair” return JSON with a text editor or this kit's scripts.
- Retain the exact utility-generated file uploaded and compare it to the filed/downloaded copy.
- Do not publish even a redacted real ITR JSON without a dedicated, reviewed sanitization process. This kit intentionally contains no JSON sample.

## 7. Validation schedule and evidence

Use `templates/validation-log.csv`. Every failed check must have an owner, corrective action and retest. `Not verified` is the required result when evidence or law is missing.

| Gate | When | Minimum validation | Pass evidence / blocker |
|---|---|---|---|
| G0 — Scope | Before requesting documents | FY/AY, residence, income source, filing history, route question and deadline identified | Scope sheet; otherwise stop |
| G1 — Inventory | Before extraction | All required periods/returns/statements indexed; duplicates and missing months identified | Document index and gaps list |
| G2 — Source extraction | Before calculations | Each amount/date/currency/tax traced to a source page/row; originals unchanged | Payment ledger source refs; unresolved values are blockers |
| G3 — Classification/FX | Before Form 67 | Correct Indian head, source country, period and separate statutory FX rules for income and tax | Source/FX ledger with official-rule reference |
| G4 — FTC | Before Form 67 submission | Eligibility, treaty/domestic route, tax borne, refund/dispute state, Indian tax limit and cap recomputed | Form 67 reconciliation with reviewer sign-off |
| G5 — Form 67 | Before the FTC claim is finalized; submit in the sequence required for that AY | Correct AY, deadline/order, entries/attachments, totals and filed proof | Portal copy/acknowledgement; do not rely on draft |
| G6 — ITR-U eligibility | Before rebuilding return | Every statutory condition, barred situation, window, tax-effect requirement and route checked | Sourced eligibility matrix; any `unknown` is a blocker |
| G7 — Old-to-new bridge | Before official utility entry | Every changed field explained; total income, losses, credits and downstream schedules recomputed | Completed old/new bridge; totals foot |
| G8 — Tax/payment | Before upload | Current official utility calculates tax/interest/fee/additional tax; payments posted to correct AY | Utility computation and challan evidence |
| G9 — Utility validation | Before submit | Correct form/version/AY; schema/utility validation; errors resolved and warnings assessed | Saved validation output and generated file |
| G10 — Independent verifier | Before user approval | Verifier rechecks law, sources, forms, schedules, computations, files and open items independently | `Verified` or `Not verified`; no self-waived blocker |
| G11 — Filing | After explicit approval | Submitted return/Form 67 copy matches approved draft; acknowledgement and e-verification captured | Portal evidence and private archived copies |
| G12 — Post-processing | When CPC response arrives | Filed values compared to processed values; demand/refund/credit difference triaged | CPC reconciliation and any response deadline |

### Required numerical tie-outs

1. Sum the payment ledger's gross income by FY/AY/country/head to the correct income schedule and FSI.
2. Sum foreign tax only once and tie it to tax certificates/payment events after refunds, reversals and disputes are considered.
3. Reconcile each FX conversion to the applicable rule, date, source rate and unrounded calculation.
4. Recompute the maximum allowable FTC under current law; Form 67/FSI/TR/ITR credit must agree after one documented rounding convention.
5. Recompute all old-to-new income, total income, tax, interest/fees, credits, challans, additional tax and net payable/refund in the current utility.
6. Match every tax payment to its challan, AY, tax head/minor head, date and portal credit. A bank debit alone does not prove correct tax credit.
7. Compare official utility output to the actual uploaded/accepted return and retain the accepted copy.
8. Cross-foot detailed tax and interest components to the final computed totals. A zero balance does not cure a stale or internally inconsistent tax/interest field.
9. For Schedule FA, reconcile account classification, A2 account balances and A3 lot coverage to source evidence. Explain cash, pending purchases and valuation cutoffs; mark unsupported historical lot allocations unresolved rather than relying on aggregate totals.

## 8. Independent verifier checklist

The preparer must hand the verifier the private evidence index, legal source/version list, payment and FX ledgers, Form 67 workpaper/filing proof, filing history, ITR-U eligibility matrix, old/new and tax bridges, schedule coverage matrix, official utility output, payment proof and exception log.

The verifier works independently and reports:

- Correct AY/FY and return route, plus the exact official authority/version used.
- Whether the foreign income is complete, gross, correctly classified and supported.
- Whether foreign tax is eligible, paid/borne, not double counted, correctly converted and within the applicable credit limit.
- Whether Form 67 is for the right AY and meets current filing timing/attachment requirements.
- Whether Form 67, income head, FSI, TR, Part B-TI/TTI and payment schedules tie.
- Whether each ITR-U eligibility question is resolved and the tax-effect/window/payment calculation is supported.
- Whether the official utility supports the proposed updated schedules, including any Schedule FA change.
- Whether A1/A2/A3 classifications avoid duplicate accounts and the A2-to-A3 bridge is supported by statements and transaction evidence.
- Whether each material historical lot date, unit count and initial value has source support or is explicitly listed as an unresolved estimate.
- All unresolved source, legal, utility, computation or proceeding issues and their filing impact.

The verifier's result is `Verified` only if all required evidence and legal gates pass. Otherwise return `Not verified` with blockers and corrections. Rerun verification after material changes.

## 9. Official sources and change control

At the start of every case and again before filing, use the official sources for that AY:

- Income-tax Act and amendments, including the relief and updated-return provisions relevant to the facts.
- Current Income-tax Rules and amendments, especially FTC/Form 67 and updated-return/tax-payment rules.
- Current notified return/Form 67/ITR-U, instructions, schema, offline utility and portal validations.
- Applicable DTAA and protocol, plus source-country proof of tax.
- Current official e-filing help/manual/FAQ for Form 67, ITR-U, payment and verification.

The Income Tax Department help page titled for the relevant AY, the e-filing downloads/utility area and the current portal are starting points, not substitutes for the Act/Rules. Save a local citation record with retrieval date. If official pages are inaccessible or blocked, ask the taxpayer to download the relevant official document and analyze it locally; do not bypass the site or infer its content from a secondary summary.

For orientation only, the Department's **“Salaried Individuals for AY 2026-27 — Returns and Forms Applicable”** help page listed Form 67 as a taxpayer statement for foreign income/FTC and described submission by the section 139(1) due date. The page also says it is an overview, not exhaustive. Use that page only for AY 2026-27 context; verify the current Rule 128 text, amendments and return-route exceptions for every actual case. [Official AY 2026-27 help page](https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-1).

Re-check Form 67 timing and filing order, ITR-U statutory window/restrictions/additional-tax computation, treaty article/rate, exchange-rate rules, utility form fields, JSON schema, attachment rules and e-verification deadline immediately before the action. Never copy a deadline, rate, field number or JSON object from this guide or an older year without that check.

## 10. Companion references and templates

- `form67-foreign-income.md` — schedule and legal control summary.
- `updated-return-itr-u.md` — ITR-U screening checklist.
- `script-runbook.md` — supported scripts, exact input formats and limitations.
- `schedule-map.md` — schedule coverage and return cross-footings.
- `document-request.md` — targeted document intake.
- `../templates/` — blank private-workpaper CSV schemas.

This guide is generic preparation support, not tax/legal advice. It does not decide an individual's eligibility, compute a final claim, file a Form 67/return, make a payment or cure foreign-asset exposure.
